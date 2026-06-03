from __future__ import annotations

from utils.database import load_posts, upsert_post


def test_upsert_post_roundtrip(tmp_path) -> None:
    db_path = tmp_path / "dashboard.db"

    upsert_post(
        {
            "date": "2026-01-01",
            "platform": "YouTube",
            "post_id": "abc123",
            "title": "Test post",
            "topic": "Testing",
            "hook": "Hook",
            "content_type": "Short",
            "views": 123,
        },
        path=db_path,
    )

    posts = load_posts(path=db_path)

    assert len(posts) == 1
    assert posts.iloc[0]["title"] == "Test post"
    assert posts.iloc[0]["views"] == 123
