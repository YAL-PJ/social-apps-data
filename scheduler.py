"""Background scheduler — runs platform collectors twice a day.

Usage:
    python scheduler.py

Runs fetch jobs at 08:00 and 20:00 local time every day.
Override times with env vars:
    FETCH_TIME_1=07:00
    FETCH_TIME_2=19:00

Logs are written to logs/scheduler.log (auto-created).
Keep this process running alongside the Streamlit app.
"""

from __future__ import annotations

import logging
import os
from pathlib import Path

import schedule
import time

# ── logging setup ────────────────────────────────────────────────────────────
_LOG_DIR = Path(__file__).parent / "logs"
_LOG_DIR.mkdir(exist_ok=True)

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s  %(levelname)-8s  %(message)s",
    handlers=[
        logging.FileHandler(_LOG_DIR / "scheduler.log"),
        logging.StreamHandler(),
    ],
)
log = logging.getLogger(__name__)


def run_all_collectors() -> None:
    """Run every enabled collector and log the result."""
    log.info("▶  Starting scheduled fetch …")

    # YouTube ----------------------------------------------------------------
    try:
        from collectors.youtube import fetch_posts as yt_fetch
        result = yt_fetch()
        log.info("YouTube: %s", result.message)
    except Exception as exc:
        log.error("YouTube collector failed: %s", exc)

    # Instagram / Facebook (Meta Graph API) — placeholder --------------------
    try:
        from collectors.instagram import fetch_posts as ig_fetch
        result = ig_fetch()
        log.info("Instagram: %s", result.message)
    except Exception as exc:
        log.error("Instagram collector failed: %s", exc)

    try:
        from collectors.facebook import fetch_posts as fb_fetch
        result = fb_fetch()
        log.info("Facebook: %s", result.message)
    except Exception as exc:
        log.error("Facebook collector failed: %s", exc)

    log.info("✓  Fetch complete.")


def main() -> None:
    time1 = os.getenv("FETCH_TIME_1", "08:00")
    time2 = os.getenv("FETCH_TIME_2", "20:00")

    schedule.every().day.at(time1).do(run_all_collectors)
    schedule.every().day.at(time2).do(run_all_collectors)

    log.info("Scheduler started. Jobs at %s and %s.", time1, time2)
    log.info("Press Ctrl+C to stop.")

    # Run once immediately on startup so you get fresh data right away.
    run_all_collectors()

    while True:
        schedule.run_pending()
        time.sleep(30)


if __name__ == "__main__":
    main()
