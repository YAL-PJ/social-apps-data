"""Configuration helpers for the content performance dashboard."""

from __future__ import annotations

import os
from pathlib import Path

from dotenv import load_dotenv

load_dotenv()

PROJECT_ROOT = Path(__file__).resolve().parents[1]
DATA_DIR = PROJECT_ROOT / "data"
DEFAULT_DATABASE_PATH = DATA_DIR / "dashboard.db"
DATABASE_PATH = Path(os.getenv("DATABASE_PATH", DEFAULT_DATABASE_PATH))

SUPPORTED_PLATFORMS = ["YouTube", "Instagram", "Facebook", "TikTok", "Threads", "X"]
CONTENT_TYPES = ["Video", "Short", "Reel", "Post", "Carousel", "Image", "Live", "Other"]
