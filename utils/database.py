"""SQLite persistence layer for posts and daily account snapshots."""

from __future__ import annotations

import sqlite3
from contextlib import contextmanager
from pathlib import Path
from typing import Any, Iterator

import pandas as pd

from utils.config import DATABASE_PATH

POST_COLUMNS = [
    "id",
    "date",
    "platform",
    "post_id",
    "post_url",
    "title",
    "topic",
    "hook",
    "content_type",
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
    "publish_hour",
    "publish_day",
    "cta",
    "score",
    "notes",
    "created_at",
    "updated_at",
]


def get_database_path(path: Path | str | None = None) -> Path:
    """Return a normalized database path and ensure its parent exists."""
    db_path = Path(path) if path else DATABASE_PATH
    db_path.parent.mkdir(parents=True, exist_ok=True)
    return db_path


@contextmanager
def connect(path: Path | str | None = None) -> Iterator[sqlite3.Connection]:
    """Open a SQLite connection with row dictionaries enabled."""
    conn = sqlite3.connect(get_database_path(path))
    conn.row_factory = sqlite3.Row
    try:
        yield conn
        conn.commit()
    finally:
        conn.close()


def init_db(path: Path | str | None = None) -> None:
    """Create database tables if they do not exist."""
    with connect(path) as conn:
        conn.execute(
            """
            CREATE TABLE IF NOT EXISTS posts (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                date TEXT NOT NULL,
                platform TEXT NOT NULL,
                post_id TEXT,
                post_url TEXT,
                title TEXT NOT NULL,
                topic TEXT,
                hook TEXT,
                content_type TEXT DEFAULT 'Video',
                views INTEGER DEFAULT 0,
                avg_watch_time REAL DEFAULT 0,
                likes INTEGER DEFAULT 0,
                comments INTEGER DEFAULT 0,
                shares INTEGER DEFAULT 0,
                saves INTEGER DEFAULT 0,
                followers_gained INTEGER DEFAULT 0,
                clicks INTEGER DEFAULT 0,
                impressions INTEGER DEFAULT 0,
                ctr REAL DEFAULT 0,
                video_length REAL DEFAULT 0,
                publish_hour INTEGER,
                publish_day TEXT,
                cta TEXT,
                score REAL DEFAULT 0,
                notes TEXT,
                created_at TEXT DEFAULT CURRENT_TIMESTAMP,
                updated_at TEXT DEFAULT CURRENT_TIMESTAMP,
                UNIQUE(platform, post_id)
            )
            """
        )
        conn.execute(
            """
            CREATE TABLE IF NOT EXISTS account_snapshots (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                snapshot_date TEXT NOT NULL,
                platform TEXT NOT NULL,
                followers INTEGER DEFAULT 0,
                total_views INTEGER DEFAULT 0,
                total_posts INTEGER DEFAULT 0,
                created_at TEXT DEFAULT CURRENT_TIMESTAMP,
                UNIQUE(snapshot_date, platform)
            )
            """
        )


def upsert_post(post: dict[str, Any], path: Path | str | None = None) -> None:
    """Insert or update a post using platform + post_id when post_id is present."""
    init_db(path)
    post = {key: post.get(key) for key in POST_COLUMNS if key not in {"id", "created_at", "updated_at"}}
    columns = list(post.keys())
    placeholders = ", ".join(["?"] * len(columns))
    update_clause = ", ".join([f"{column}=excluded.{column}" for column in columns if column != "post_id"])

    if post.get("post_id"):
        query = f"""
            INSERT INTO posts ({', '.join(columns)})
            VALUES ({placeholders})
            ON CONFLICT(platform, post_id) DO UPDATE SET
                {update_clause},
                updated_at=CURRENT_TIMESTAMP
        """
        values = [post[column] for column in columns]
    else:
        query = f"INSERT INTO posts ({', '.join(columns)}) VALUES ({placeholders})"
        values = [post[column] for column in columns]

    with connect(path) as conn:
        conn.execute(query, values)


def delete_post(post_id: int, path: Path | str | None = None) -> None:
    """Delete a post by internal id."""
    init_db(path)
    with connect(path) as conn:
        conn.execute("DELETE FROM posts WHERE id = ?", (post_id,))


def load_posts(path: Path | str | None = None) -> pd.DataFrame:
    """Load all posts as a pandas DataFrame."""
    init_db(path)
    with connect(path) as conn:
        df = pd.read_sql_query("SELECT * FROM posts ORDER BY date DESC, id DESC", conn)
    if df.empty:
        return pd.DataFrame(columns=POST_COLUMNS)
    df["date"] = pd.to_datetime(df["date"], errors="coerce")
    return df


def load_account_snapshots(path: Path | str | None = None) -> pd.DataFrame:
    """Load account snapshots as a pandas DataFrame."""
    init_db(path)
    with connect(path) as conn:
        df = pd.read_sql_query("SELECT * FROM account_snapshots ORDER BY snapshot_date DESC", conn)
    if not df.empty:
        df["snapshot_date"] = pd.to_datetime(df["snapshot_date"], errors="coerce")
    return df
