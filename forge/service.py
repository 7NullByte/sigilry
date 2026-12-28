import json
from urllib.parse import parse_qs
from . import github
from .data import ANIMATIONS, GITHUB, ICONS, PRESETS, STYLES, THEMES
from .render import badge

def respond(query):
    """Query string -> (content type, body, cache seconds)."""
    if len(query) > 1000:
        raise ValueError("query too long")
    q = {k: v[0] for k, v in parse_qs(query, max_num_fields=20).items()}
    if "list" in q:
        catalog = {"presets": PRESETS, "styles": STYLES, "icons": list(ICONS), "themes": list(THEMES),
                   "animations": ANIMATIONS, "github": GITHUB}
        return "application/json", json.dumps(catalog), 3600
    metric = q.get("github")
    if not metric:
        return "image/svg+xml", badge(q), 86400
    if metric not in GITHUB:
        raise ValueError("unknown github metric")
    try:
        label, message, icon = github.fetch(metric, q)
    except (OSError, KeyError):
        return "image/svg+xml", badge({"label": metric, "message": "unavailable", "color": "gray"}), 60
    return "image/svg+xml", badge({"label": label, "icon": icon, **q, "message": message}), 1800
