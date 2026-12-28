import re
from html import escape
from .data import ICONS, PRESETS, THEMES, STYLES, ANIMATIONS

NAMED = {"red": "cf222e", "green": "2ea44f", "blue": "1f6feb", "yellow": "b08800", "orange": "db6d28",
         "purple": "8957e5", "pink": "bf3989", "gray": "6e7781", "black": "111111", "white": "ffffff"}

def color(value, fallback):
    value = NAMED.get(value, value or fallback).lstrip("#")
    if not re.fullmatch(r"[0-9a-fA-F]{3}|[0-9a-fA-F]{6}", value):
        raise ValueError("bad color")
    return "#" + value

def readable(background):
    h = background[1:]
    if len(h) == 3:
        h = "".join(c * 2 for c in h)
    r, g, b = (int(h[i:i + 2], 16) for i in (0, 2, 4))
    return "#111111" if r * .299 + g * .587 + b * .114 > 160 else "#ffffff"

def width_of(text, size):
    return round(sum(.32 if c in "ijlI.,:;!|' " else .9 if c in "mwMW@%" else .68 if c.isupper() else .58 for c in text) * size)

def choose(q, key, allowed, default):
    value = q.get(key) or default
    if value not in allowed:
        raise ValueError(f"unknown {key}")
    return value

def icon(name, x, y, size, fill):
    px = size / 8
    d = "".join(f"M{x + c * px:g} {y + r * px:g}h{px:g}v{px:g}h-{px:g}z"
                for r, row in enumerate(ICONS[name]) for c in range(8) if row & (128 >> c))
    return f'<path fill="{fill}" shape-rendering="crispEdges" d="{d}"/>'

def badge(q):
    preset = {}
    if q.get("preset"):
        preset = PRESETS.get(q["preset"])
        if not preset:
            raise ValueError("unknown preset")
    q = {**preset, **{k: v for k, v in q.items() if v != ""}}
    style = choose(q, "style", STYLES, "flat")
    anim = choose(q, "anim", ANIMATIONS, "none")
    theme = THEMES[choose(q, "theme", THEMES, "classic")]
    label, message = str(q.get("label", ""))[:40], str(q.get("message", "badge"))[:60]
    left = color(q.get("labelColor"), theme[0])
    right = color(q.get("color"), theme[1])
    end = color(q.get("gradient"), right)
    progress = q.get("progress")
    if progress is not None:
        if not re.fullmatch(r"\d{1,3}", str(progress)) or int(progress) > 100:
            raise ValueError("progress is 0 to 100")
        progress = int(progress)
        message = str(q["message"])[:60] if q.get("message") else f"{progress}%"
    scale = q.get("scale", "1")
    if not re.fullmatch(r"[0-9](\.[0-9]{1,2})?", str(scale)) or not .5 <= float(scale) <= 4:
        raise ValueError("scale is 0.5 to 4")
    name = q.get("icon")
    if name and name != "none" and name not in ICONS:
        raise ValueError("unknown icon")
    name = None if name == "none" else name

    big = style in ("big", "pixel")
    h, size = (28, 11) if big else (20, 11)
    if big:
        label, message = label.upper(), message.upper()
    font = "monospace" if style == "pixel" else "Verdana,DejaVu Sans,sans-serif"
    pad = 10 if big else 7
    iw = 15 if name else 0
    lt = width_of(label, size) if label else 0
    mt = width_of(message, size)
    lw = lt + iw + pad * 2 - (4 if name and not label else 0) if label or name else 0
    mw = mt + pad * 2
    if progress is not None:
        mw = max(mw, 70)
    w = lw + mw
    radius = {"flat": 3, "plastic": 4, "pill": h / 2, "neon": 4, "outline": 4}.get(style, 0)
    if q.get("radius"):
        if not re.fullmatch(r"\d{1,2}", q["radius"]):
            raise ValueError("radius is a number")
        radius = min(int(q["radius"]), h / 2)

    hollow = style in ("outline", "neon")
    fill = f"url(#g)" if end != right else right
    text_color = color(q.get("textColor"), "") if q.get("textColor") else None
    left_text = text_color or (right if hollow else readable(left))
    right_text = text_color or (right if hollow else readable(right))
    base = y = h / 2 + 4
    defs = f'<clipPath id="c"><rect width="{w}" height="{h}" rx="{radius}"/></clipPath>'
    if end != right:
        defs += f'<linearGradient id="g"><stop stop-color="{right}"/><stop offset="1" stop-color="{end}"/></linearGradient>'
    if style == "plastic":
        defs += '<linearGradient id="p" x2="0" y2="1"><stop stop-color="#fff" stop-opacity=".25"/><stop offset="1" stop-opacity=".25"/></linearGradient>'

    if hollow:
        bg = f'<rect width="{w}" height="{h}" fill="#0d1117"/>' if style == "neon" else ""
        bg += f'<rect x=".75" y=".75" width="{w - 1.5}" height="{h - 1.5}" rx="{radius}" fill="none" stroke="{fill}" stroke-width="1.5"/>'
        if lw:
            bg += f'<rect x="{lw}" y="4" width="1" height="{h - 8}" fill="{right}"/>'
    else:
        bg = f'<rect width="{lw}" height="{h}" fill="{left}"/><rect x="{lw}" width="{mw}" height="{h}" fill="{fill}"/>'
    if progress is not None:
        bg += f'<rect x="{lw}" y="{h - 3}" width="{mw * progress / 100:g}" height="3" fill="{right_text}"/>'
        y = base - 1
    if style == "plastic":
        bg += f'<rect width="{w}" height="{h}" fill="url(#p)"/>'
    if style == "pixel":
        bg += "".join(f'<rect x="{x}" y="{h - 4}" width="{n}" height="4" opacity=".25"/>' for x, n in ((0, w),))

    def text(x, value, length, fill_color):
        if not value:
            return ""
        weight = ' font-weight="bold"' if big else ""
        return (f'<text x="{x:g}" y="{y:g}" fill="{fill_color}" textLength="{length}" lengthAdjust="spacingAndGlyphs"{weight}>'
                f'{escape(value)}</text>')

    content = (icon(name, pad - 1, h / 2 - 6, 12, left_text) if name else "") + text(pad + iw, label, lt, left_text)
    content += text(lw + (mw - mt) / 2, message, mt, right_text)
    css = {"none": "", "pulse": ".a{animation:p 2s ease-in-out infinite}@keyframes p{50%{opacity:.55}}",
           "blink": ".a{animation:b 1.2s step-end infinite}@keyframes b{50%{opacity:.3}}",
           "float": ".a{animation:f 2s ease-in-out infinite}@keyframes f{50%{transform:translateY(-1.5px)}}",
           "shine": ".s{animation:s 2.8s linear infinite}@keyframes s{to{transform:translateX(%dpx)}}" % (w + 60)}[anim]
    if anim != "none":
        css += "@media(prefers-reduced-motion:reduce){.a,.s{animation:none}}"
    shine = f'<path class="s" d="M-30 0h14l-10 {h}h-14z" fill="#fff" opacity=".35"/>' if anim == "shine" else ""
    title = escape(f"{label}: {message}" if label else message)
    k = float(scale)
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{w * k:g}" height="{h * k:g}" viewBox="0 0 {w} {h}" role="img" aria-label="{title}">'
            f'<title>{title}</title><style>{css}</style><defs>{defs}</defs><g clip-path="url(#c)">{bg}{shine}'
            f'<g class="a" font-family="{font}" font-size="{size}">{content}</g></g></svg>')
