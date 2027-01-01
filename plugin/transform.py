from datetime import datetime, timedelta, timezone
from html import unescape
from html.parser import HTMLParser
from urllib.parse import urlsplit


class TextOnly(HTMLParser):
    def __init__(self):
        super().__init__()
        self.parts = []

    def handle_data(self, data):
        self.parts.append(data)


def clean_title(value):
    parser = TextOnly()
    parser.feed(str(value or ""))
    return " ".join(unescape("".join(parser.parts)).split()) or "Untitled"


def rows(value):
    # TRMNL wraps array responses in a data key.
    if isinstance(value, dict):
        value = value.get("data", [])
    return value if isinstance(value, list) else []


def local_date(value, offset):
    try:
        stamp = datetime.fromisoformat(str(value).replace("Z", "+00:00"))
        if stamp.tzinfo is None:
            stamp = stamp.replace(tzinfo=timezone.utc)
        return (stamp.astimezone(timezone.utc) + timedelta(seconds=offset)).date()
    except (ValueError, TypeError, OverflowError):
        return None


def run(input):
    data = input or {}
    fields = ((data.get("trmnl") or {}).get("plugin_settings") or {}).get("custom_fields_values") or {}
    site = urlsplit(str(fields.get("site") or "").strip())
    if site.scheme != "https" or not site.hostname:
        raise ValueError("Enter the public HTTPS URL of your WordPress site")
    recent = rows(data.get("IDX_0"))
    activity = rows(data.get("IDX_1"))
    posts = []
    for post in recent[:8]:
        title = post.get("title") or {}
        link = str(post.get("link") or "")
        if urlsplit(link).scheme not in ("http", "https"):
            continue
        posts.append({"title": clean_title(title.get("rendered") if isinstance(title, dict) else title),
                      "link": link, "date": post.get("date") or ""})
    try:
        offset = int(((data.get("trmnl") or {}).get("user") or {}).get("utc_offset") or 0)
    except (ValueError, TypeError):
        offset = 0
    if not -86400 < offset < 86400:
        offset = 0
    today = (datetime.now(timezone.utc) + timedelta(seconds=offset)).date()
    days = []
    for offset in range(6, -1, -1):
        day = today - timedelta(days=offset)
        count = sum(1 for post in activity if local_date(post.get("date_gmt"), offset) == day)
        days.append({"date": day.isoformat(), "count": count})
    peak = max([d["count"] for d in days] + [1])
    for i, day in enumerate(days):
        day["x"] = i * 100 + 15
        day["height"] = round(80 * day["count"] / peak, 2)
        day["y"] = round(80 - day["height"], 2)
    busiest = max(days, key=lambda day: day["count"])
    return {"site_name": site.hostname, "busiest_count": busiest["count"],
            "busiest_date": busiest["date"], "posts": posts, "days": days,
            "today_count": days[-1]["count"], "week_count": sum(d["count"] for d in days),
            "sample_limited": len(activity) >= 100}
