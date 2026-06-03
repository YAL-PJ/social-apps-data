"""instagram connector placeholder.

The MVP starts with manual entry. This file reserves the integration point for the
future official API / CSV importer for this platform.
"""

from __future__ import annotations

from collectors.base import CollectorResult

PLATFORM = "instagram"


def fetch_posts() -> CollectorResult:
    """Return a clear placeholder result until the API connector is implemented."""
    return CollectorResult(platform=PLATFORM, posts_imported=0, message="Connector not implemented yet")
