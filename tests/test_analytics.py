from __future__ import annotations

import pandas as pd

from utils.analytics import enrich_posts, group_performance, summary_metrics, top_posts


def sample_posts() -> pd.DataFrame:
    return pd.DataFrame(
        [
            {
                "id": 1,
                "date": "2026-01-01",
                "platform": "YouTube",
                "title": "Strong video",
                "topic": "Dashboards",
                "hook": "Hook A",
                "views": 1000,
                "avg_watch_time": 12,
                "likes": 100,
                "comments": 10,
                "shares": 5,
                "saves": 3,
                "followers_gained": 7,
                "video_length": 30,
            },
            {
                "id": 2,
                "date": "2026-01-02",
                "platform": "TikTok",
                "title": "Small video",
                "topic": "Automation",
                "hook": "Hook B",
                "views": 100,
                "avg_watch_time": 5,
                "likes": 4,
                "comments": 1,
                "shares": 1,
                "saves": 0,
                "followers_gained": 1,
                "video_length": 15,
            },
        ]
    )


def test_summary_metrics_returns_expected_totals() -> None:
    metrics = summary_metrics(sample_posts())

    assert metrics["total_views"] == 1100
    assert metrics["total_posts"] == 2
    assert metrics["top_post"] == "Strong video"
    assert metrics["top_platform"] == "YouTube"


def test_enrich_posts_adds_engagement_and_score() -> None:
    enriched = enrich_posts(sample_posts())

    assert "engagement_rate" in enriched.columns
    assert "performance_score" in enriched.columns
    assert enriched.loc[0, "engagement_rate"] > enriched.loc[1, "engagement_rate"]


def test_group_performance_aggregates_by_platform() -> None:
    performance = group_performance(sample_posts(), "platform")

    assert list(performance["platform"]) == ["YouTube", "TikTok"]
    assert performance.iloc[0]["views"] == 1000


def test_top_posts_sorts_by_views() -> None:
    ranked = top_posts(sample_posts())

    assert ranked.iloc[0]["title"] == "Strong video"
