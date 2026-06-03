"""Analytics helpers for the Streamlit dashboard pages."""

from __future__ import annotations

import pandas as pd


def enrich_posts(df: pd.DataFrame) -> pd.DataFrame:
    """Add derived columns used by charts, scoring, and filtering."""
    if df.empty:
        return df.copy()

    enriched = df.copy()
    numeric_columns = [
        "views",
        "avg_watch_time",
        "likes",
        "comments",
        "shares",
        "saves",
        "followers_gained",
        "clicks",
        "impressions",
        "ctr",
        "video_length",
        "score",
    ]
    for column in numeric_columns:
        if column in enriched:
            enriched[column] = pd.to_numeric(enriched[column], errors="coerce").fillna(0)

    enriched["date"] = pd.to_datetime(enriched["date"], errors="coerce")
    enriched["publish_day"] = enriched["date"].dt.day_name()
    enriched["engagements"] = enriched[["likes", "comments", "shares", "saves"]].sum(axis=1)
    enriched["engagement_rate"] = (enriched["engagements"] / enriched["views"].replace(0, pd.NA) * 100).fillna(0)
    enriched["views_per_second"] = (enriched["views"] / enriched["video_length"].replace(0, pd.NA)).fillna(0)
    enriched["performance_score"] = calculate_performance_score(enriched)
    return enriched


def calculate_performance_score(df: pd.DataFrame) -> pd.Series:
    """Calculate a simple normalized content score from views and engagement."""
    if df.empty:
        return pd.Series(dtype="float64")

    views = pd.to_numeric(df.get("views", 0), errors="coerce").fillna(0)
    engagement_rate = pd.to_numeric(df.get("engagement_rate", 0), errors="coerce").fillna(0)
    followers_gained = pd.to_numeric(df.get("followers_gained", 0), errors="coerce").fillna(0)

    max_views = max(float(views.max()), 1.0)
    max_followers = max(float(followers_gained.max()), 1.0)

    return ((views / max_views) * 70 + engagement_rate.clip(0, 20) * 1.5 + (followers_gained / max_followers) * 10).round(2)


def summary_metrics(df: pd.DataFrame) -> dict[str, float | int | str]:
    """Return high-level KPIs for the dashboard header."""
    enriched = enrich_posts(df)
    if enriched.empty:
        return {
            "total_views": 0,
            "total_posts": 0,
            "avg_views": 0,
            "avg_watch_time": 0,
            "top_post": "אין נתונים",
            "top_platform": "אין נתונים",
        }

    top_post_row = enriched.sort_values("views", ascending=False).iloc[0]
    platform_totals = enriched.groupby("platform", dropna=False)["views"].sum().sort_values(ascending=False)

    return {
        "total_views": int(enriched["views"].sum()),
        "total_posts": int(len(enriched)),
        "avg_views": round(float(enriched["views"].mean()), 2),
        "avg_watch_time": round(float(enriched["avg_watch_time"].mean()), 2),
        "top_post": str(top_post_row.get("title", "אין נתונים")),
        "top_platform": str(platform_totals.index[0]) if not platform_totals.empty else "אין נתונים",
    }


def top_posts(df: pd.DataFrame, limit: int = 10) -> pd.DataFrame:
    """Return the top posts sorted by views."""
    enriched = enrich_posts(df)
    if enriched.empty:
        return enriched
    return enriched.sort_values(["views", "engagement_rate"], ascending=False).head(limit)


def group_performance(df: pd.DataFrame, dimension: str) -> pd.DataFrame:
    """Aggregate content performance by platform, topic, hook, or another dimension."""
    enriched = enrich_posts(df)
    if enriched.empty or dimension not in enriched:
        return pd.DataFrame(columns=[dimension, "posts", "views", "avg_views", "engagement_rate", "performance_score"])

    return (
        enriched.groupby(dimension, dropna=False)
        .agg(
            posts=("id", "count"),
            views=("views", "sum"),
            avg_views=("views", "mean"),
            engagement_rate=("engagement_rate", "mean"),
            performance_score=("performance_score", "mean"),
        )
        .reset_index()
        .sort_values("views", ascending=False)
    )
