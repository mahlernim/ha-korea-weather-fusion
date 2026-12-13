"""Provider timestamps for current fields, independent of forecast dates."""

import re
from datetime import datetime

from .source import KOREA_TZ


def provider_time(text: str, fetched: datetime) -> datetime | None:
    """Use the closest Korean year for a partial date, including New Year."""
    match = re.search(
        r"(?<![\d.])(?:(\d{4})\.)?(\d{1,2})\.(\d{1,2})\."
        r"(?:\([월화수목금토일]\))?\s+(\d{1,2}):(\d{2})(?!\d)",
        text,
    )
    if not match:
        return None
    year, *parts = match.groups()
    now = fetched.astimezone(KOREA_TZ)
    years = [int(year)] if year else range(now.year - 1, now.year + 2)
    candidates = []
    for y in years:
        try:
            candidates.append(datetime(y, *map(int, parts), tzinfo=KOREA_TZ))
        except ValueError:
            continue
    return min(candidates, key=lambda stamp: abs(stamp - now), default=None)
