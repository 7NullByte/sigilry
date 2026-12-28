import json
from urllib.parse import parse_qs
from . import github
from . import library
from .data import ANIMATIONS, FONTS, GITHUB, ICONS, PRESETS, STYLES, THEMES
from .render import badge, stack

def respond(query):
    """Query string -> (content type, body, cache seconds)."""
    if len(query) > 2000:
        raise ValueError("query too long")
    q = {k: v[0] for k, v in parse_qs(query, max_num_fields=40).items()}
    if q.get("list") == "logos":
        return "application/json", json.dumps([[k, v[0]] for k, v in library.ICONS.items() if k not in PRESETS]), 86400
    if "list" in q:
        catalog = {"presets": PRESETS, "styles": STYLES, "icons": list(ICONS), "themes": list(THEMES),
                   "animations": ANIMATIONS, "github": GITHUB, "fonts": list(FONTS)}
        return "application/json", json.dumps(catalog), 3600
    if q.get("stack"):
        return "image/svg+xml", stack(q), 86400
    metric = q.get("github")
    if not metric:
        return "image/svg+xml", badge(q), 3600 if "until" in q else 86400
    if metric not in GITHUB:
        raise ValueError("unknown github metric")
    try:
        label, message, icon = github.fetch(metric, q)
    except (OSError, KeyError):
        return "image/svg+xml", badge({"label": metric, "message": "unavailable", "color": "gray"}), 60
    return "image/svg+xml", badge({"label": label, "icon": icon, **q, "message": message}), 1800
