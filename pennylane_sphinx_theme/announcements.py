"""Editable announcement content for the documentation website.

Like coach_marks.py, this is maintained separately from the website's
packages/shared-content/src/content/banner.ts. Coordinate updates to both
sites when a campaign is shared; publishing docs changes requires a rebuild.
"""

ANNOUNCEMENT_BANNER = {
    "enabled": True,
    "body": [
        "Something big is coming to PennyLane → ",
        {
            "type": "link",
            "text": "Subscribe to our newsletter",
            "href": "https://bit.ly/4AFto3M",
        },
    ],
    # Optional expiryDateTime: an ISO 8601 timestamp including its timezone.
}


def normalize_banner(value):
    """Accept the original string/dictionary option as well as structured content."""
    if not value:
        return {}
    if isinstance(value, str):
        return {"enabled": True, "body": [value]}
    banner = dict(value)
    if "body" not in banner:
        body = []
        for key in ("badge", "text"):
            if banner.get(key):
                body.append(str(banner[key]) + " ")
        if banner.get("href"):
            body.append(
                {
                    "type": "link",
                    "text": banner.get("link_text") or banner["href"],
                    "href": banner["href"],
                }
            )
        banner["body"] = body
    return banner
