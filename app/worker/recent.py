from datetime import datetime, timedelta, timezone
from email.utils import parsedate_to_datetime


def recent(items, max_days=30):
    """Keep only articles with a known date inside the window."""
    cutoff = datetime.now(timezone.utc) - timedelta(days=max_days)
    kept = []
    for a in items:
        raw = a.get("published_date") or ""
        try:
            try:
                d = parsedate_to_datetime(raw)
            except (TypeError, ValueError):
                d = datetime.fromisoformat(raw.replace("Z", "+00:00"))
            if d.tzinfo is None:
                d = d.replace(tzinfo=timezone.utc)
        except (TypeError, ValueError):
            continue
        if d >= cutoff:
            kept.append(a)
    return kept
