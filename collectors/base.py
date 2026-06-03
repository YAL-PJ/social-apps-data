"""Shared connector interfaces for future social platform integrations."""

from __future__ import annotations

from dataclasses import dataclass
from typing import Protocol


@dataclass(frozen=True)
class CollectorResult:
    """Normalized result returned by a platform collector."""

    platform: str
    posts_imported: int
    message: str


class ContentCollector(Protocol):
    """Protocol every platform connector should implement."""

    platform: str

    def fetch_posts(self) -> CollectorResult:
        """Fetch content analytics and save normalized posts."""
        ...
