"""YouTube Data API v3 + YouTube Analytics API collector.

Authentication: OAuth 2.0 (required for watch time, impressions, CTR).
Credentials file: client_secret.json (downloaded from Google Cloud Console).
Token cache:      data/youtube_token.json (auto-refreshed, never commit).

Environment variables used (all optional overrides):
    YOUTUBE_CLIENT_SECRETS  path to client_secret.json  (default: client_secret.json)
    YOUTUBE_TOKEN_FILE      path to token cache          (default: data/youtube_token.json)
    YOUTUBE_MAX_RESULTS     videos fetched per run       (default: 50)
"""

from __future__ import annotations

import json
import os
from datetime import datetime, timedelta, timezone
from pathlib import Path
from typing import Any

from collectors.base import CollectorResult
from utils.database import upsert_post

PLATFORM = "YouTube"

# OAuth scopes needed:
#   - youtube.readonly  → video list, snippet, statistics
#   - yt-analytics.readonly → watch time, impressions, CTR
SCOPES = [
    "https://www.googleapis.com/auth/youtube.readonly",
    "https://www.googleapis.com/auth/yt-analytics.readonly",
]

_PROJECT_ROOT = Path(__file__).resolve().parents[1]
_DEFAULT_SECRETS = _PROJECT_ROOT / "client_secret.json"
_DEFAULT_TOKEN = _PROJECT_ROOT / "data" / "youtube_token.json"


def _get_credentials():
    """Return valid OAuth2 credentials, running browser flow if needed."""
    from google.oauth2.credentials import Credentials
    from google_auth_oauthlib.flow import InstalledAppFlow
    from google.auth.transport.requests import Request

    secrets_path = Path(os.getenv("YOUTUBE_CLIENT_SECRETS", _DEFAULT_SECRETS))
    token_path = Path(os.getenv("YOUTUBE_TOKEN_FILE", _DEFAULT_TOKEN))
    token_path.parent.mkdir(parents=True, exist_ok=True)

    creds: Credentials | None = None
    if token_path.exists():
        creds = Credentials.from_authorized_user_file(str(token_path), SCOPES)

    if not creds or not creds.valid:
        if creds and creds.expired and creds.refresh_token:
            creds.refresh(Request())
        else:
            if not secrets_path.exists():
                raise FileNotFoundError(
                    f"client_secret.json not found at {secrets_path}. "
                    "Download it from Google Cloud Console → APIs & Services → Credentials."
                )
            flow = InstalledAppFlow.from_client_secrets_file(str(secrets_path), SCOPES)
            creds = flow.run_local_server(port=0)
        token_path.write_text(creds.to_json())

    return creds


def _build_services():
    """Return authenticated YouTube Data and Analytics service clients."""
    from googleapiclient.discovery import build

    creds = _get_credentials()
    yt = build("youtube", "v3", credentials=creds)
    yta = build("youtubeAnalytics", "v2", credentials=creds)
    return yt, yta


def _get_channel_id(yt_service) -> str:
    """Return the authenticated user's channel ID."""
    response = yt_service.channels().list(part="id", mine=True).execute()
    items = response.get("items", [])
    if not items:
        raise RuntimeError("No YouTube channel found for this account.")
    return items[0]["id"]


def _fetch_video_ids(yt_service, channel_id: str, max_results: int) -> list[str]:
    """Return up to max_results recent video IDs from the channel."""
    ids: list[str] = []
    page_token: str | None = None

    while len(ids) < max_results:
        batch = min(50, max_results - len(ids))
        params: dict[str, Any] = {
            "part": "id",
            "channelId": channel_id,
            "maxResults": batch,
            "order": "date",
            "type": "video",
        }
        if page_token:
            params["pageToken"] = page_token

        resp = yt_service.search().list(**params).execute()
        for item in resp.get("items", []):
            vid_id = item.get("id", {}).get("videoId")
            if vid_id:
                ids.append(vid_id)

        page_token = resp.get("nextPageToken")
        if not page_token:
            break

    return ids


def _fetch_video_details(yt_service, video_ids: list[str]) -> dict[str, dict]:
    """Return snippet + statistics for each video ID (batched in groups of 50)."""
    details: dict[str, dict] = {}
    for i in range(0, len(video_ids), 50):
        batch = video_ids[i : i + 50]
        resp = yt_service.videos().list(
            part="snippet,statistics,contentDetails",
            id=",".join(batch),
        ).execute()
        for item in resp.get("items", []):
            details[item["id"]] = item
    return details


def _parse_duration_seconds(iso_duration: str) -> float:
    """Convert ISO 8601 duration (PT1M30S) to seconds."""
    import re
    pattern = re.compile(r"PT(?:(\d+)H)?(?:(\d+)M)?(?:(\d+)S)?")
    m = pattern.match(iso_duration or "")
    if not m:
        return 0.0
    hours, minutes, seconds = (int(x or 0) for x in m.groups())
    return float(hours * 3600 + minutes * 60 + seconds)


def _fetch_analytics_for_video(
    yta_service, video_id: str, published_at: str
) -> dict[str, float]:
    """Fetch watch time, impressions, CTR from YouTube Analytics for one video."""
    try:
        pub_date = datetime.fromisoformat(published_at.replace("Z", "+00:00"))
        start = pub_date.strftime("%Y-%m-%d")
        end = (datetime.now(timezone.utc) + timedelta(days=1)).strftime("%Y-%m-%d")

        resp = yta_service.reports().query(
            ids="channel==MINE",
            startDate=start,
            endDate=end,
            metrics="estimatedMinutesWatched,impressions,impressionClickThroughRate",
            dimensions="video",
            filters=f"video=={video_id}",
        ).execute()

        rows = resp.get("rows", [])
        if not rows:
            return {}

        # rows[0] = [video_id, estimatedMinutesWatched, impressions, CTR]
        _, minutes_watched, impressions, ctr = rows[0]
        return {
            "avg_watch_time": round(float(minutes_watched) * 60, 1),  # convert to seconds
            "impressions": int(impressions),
            "ctr": round(float(ctr) * 100, 2),  # API returns 0-1 fraction
        }
    except Exception:
        return {}


def fetch_posts(max_results: int | None = None) -> CollectorResult:
    """Fetch recent YouTube videos and upsert them into the local database."""
    if max_results is None:
        max_results = int(os.getenv("YOUTUBE_MAX_RESULTS", 50))

    try:
        yt, yta = _build_services()
    except FileNotFoundError as exc:
        return CollectorResult(platform=PLATFORM, posts_imported=0, message=str(exc))
    except Exception as exc:
        return CollectorResult(platform=PLATFORM, posts_imported=0, message=f"Auth error: {exc}")

    try:
        channel_id = _get_channel_id(yt)
        video_ids = _fetch_video_ids(yt, channel_id, max_results)
        if not video_ids:
            return CollectorResult(platform=PLATFORM, posts_imported=0, message="No videos found on channel.")

        video_details = _fetch_video_details(yt, video_ids)
    except Exception as exc:
        return CollectorResult(platform=PLATFORM, posts_imported=0, message=f"API error: {exc}")

    imported = 0
    errors = 0
    for vid_id, item in video_details.items():
        try:
            snippet = item.get("snippet", {})
            stats = item.get("statistics", {})
            content = item.get("contentDetails", {})

            published_at: str = snippet.get("publishedAt", "")
            pub_dt = datetime.fromisoformat(published_at.replace("Z", "+00:00"))

            analytics = _fetch_analytics_for_video(yta, vid_id, published_at)

            duration_sec = _parse_duration_seconds(content.get("duration", ""))
            # YouTube Shorts = vertical video ≤ 60 s
            content_type = "Short" if duration_sec <= 60 else "Video"

            post: dict[str, Any] = {
                "date": pub_dt.strftime("%Y-%m-%d"),
                "platform": PLATFORM,
                "post_id": vid_id,
                "post_url": f"https://www.youtube.com/watch?v={vid_id}",
                "title": snippet.get("title", ""),
                "topic": "",
                "hook": "",
                "content_type": content_type,
                "views": int(stats.get("viewCount", 0)),
                "likes": int(stats.get("likeCount", 0)),
                "comments": int(stats.get("commentCount", 0)),
                "shares": 0,
                "saves": int(stats.get("favoriteCount", 0)),
                "followers_gained": 0,
                "clicks": 0,
                "impressions": analytics.get("impressions", 0),
                "ctr": analytics.get("ctr", 0.0),
                "avg_watch_time": analytics.get("avg_watch_time", 0.0),
                "video_length": duration_sec,
                "publish_hour": pub_dt.hour,
                "publish_day": pub_dt.strftime("%A"),
                "cta": "",
                "notes": "",
            }
            upsert_post(post)
            imported += 1
        except Exception:
            errors += 1

    msg = f"Imported {imported} videos."
    if errors:
        msg += f" {errors} error(s) skipped."
    return CollectorResult(platform=PLATFORM, posts_imported=imported, message=msg)
