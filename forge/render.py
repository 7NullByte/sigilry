import hashlib
import re
from datetime import date
from html import escape
from .data import ICONS, PRESETS, THEMES, STYLES, LEGACY_STYLES, ANIMATIONS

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
    return round(sum(.32 if c in "ijlI.,:;!|' " else .9 if c in "mwMW@%■□★☆" else .68 if c.isupper() else .58 for c in text) * size)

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

def emblem(kind, q, x, y, size, fill):
    """Pixel icon, a monogram, or a mirrored sigil unique to the text."""
    seed = str(q.get("message") or q.get("label") or "sigil")
    if kind == "mono":
        letters = q.get("mono") or "".join(c for c in seed if c.isalnum() or c in "+#")[:2]
        return (f'<text x="{x + size / 2:g}" y="{y + size * .82:g}" text-anchor="middle" font-weight="bold" '
                f'font-size="{size * .7:g}" fill="{fill}" textLength="{size if len(letters) > 2 else size * .8 if len(letters) > 1 else size * .5:g}" lengthAdjust="spacingAndGlyphs">{escape(letters[:3])}</text>')
    if kind != "sigil":
        return icon(kind, x, y, size, fill)
    bits = int.from_bytes(hashlib.sha256(seed.lower().encode()).digest()[:4], "big") | 1 << 12
    px = size / 5
    d = "".join(f"M{x + c * px:g} {y + row * px:g}h{px:g}v{px:g}h-{px:g}z"
                for row in range(5) for c in range(5) if bits >> (row * 3 + min(c, 4 - c)) & 1)
    return f'<path fill="{fill}" d="{d}"/>'

def shape(style, w, h, radius):
    m = h / 2
    if style == "gem":
        return f'<path d="M8 0H{w - 8}L{w} {m:g}L{w - 8} {h}H8L0 {m:g}z"/>'
    if style == "banner":
        return f'<path d="M0 0H{w}L{w - 7} {m:g}L{w} {h}H0z"/>'
    if style == "cartridge":
        return f'<path d="M4 0H{w - 4}V4H{w}V{h}H0V4H4z"/>'
    if style == "stamp":
        n = int((w - 4) // 8)
        top = "".join(f"H{4 + i * 8}a2 2 0 0 0 4 0" for i in range(n))
        bottom = "".join(f"H{8 + i * 8}a2 2 0 0 0-4 0" for i in reversed(range(n)))
        return f'<path d="M0 0{top}H{w}V{h}{bottom}H0z"/>'
    if style == "keycap":
        return f'<rect width="{w}" height="{h}" rx="6"/>'
    if style == "cut":
        return f'<path d="M6 0H{w}V{h - 6}L{w - 6} {h}H0V6z"/>'
    if style == "ticket":
        m = h / 2
        return f'<path d="M0 0H{w}V{m - 4}a4 4 0 0 0 0 8V{h}H0V{m + 4}a4 4 0 0 0 0-8z"/>'
    if style == "sigil":
        return f'<path d="M16 0H{w - 5}L{w} 5V{h - 5}L{w - 5} {h}H16L0 {h / 2}z"/>'
    if style == "brick":
        studs = "".join(f'<rect x="{x}" width="10" height="6" rx="1"/>' for x in range(5, w - 12, 16))
        return f'{studs}<rect y="4" width="{w}" height="{h - 4}" rx="2"/>'
    return f'<rect width="{w}" height="{h}" rx="{radius}"/>'

def badge(q, uid=""):
    preset = {}
    if q.get("preset"):
        preset = PRESETS.get(q["preset"])
        if not preset:
            raise ValueError("unknown preset")
    q = {**preset, **{k: v for k, v in q.items() if v != ""}}
    style = choose(q, "style", STYLES + LEGACY_STYLES, "sigil")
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
    if q.get("until"):
        try:
            days = (date.fromisoformat(q["until"]) - date.today()).days
        except ValueError:
            raise ValueError("until is YYYY-MM-DD")
        message = f"{days} days left" if days > 0 else "today!" if days == 0 else "done"
    level = q.get("level")
    if level:
        if level not in ("1", "2", "3", "4", "5"):
            raise ValueError("level is 1 to 5")
        message = " ".join("■" * int(level) + "□" * (5 - int(level)))
    if q.get("rating"):
        if q["rating"] not in ("1", "2", "3", "4", "5"):
            raise ValueError("rating is 1 to 5")
        message = "★" * int(q["rating"]) + "☆" * (5 - int(q["rating"]))
    name = q.get("icon")
    if name and name not in ("none", "mono", "sigil") and name not in ICONS:
        raise ValueError("unknown icon")
    name = None if name == "none" else name

    q = {**q, "message": message}
    if style == "sigil":
        name = name or "sigil"
    big = style in ("big", "pixel")
    h, size = (28, 11) if big else (20, 11) if style in LEGACY_STYLES else (24, 11)
    if big:
        label, message = label.upper(), message.upper()
    if style == "brick":
        h = 24
    if style == "terminal":
        label, left, right = "$ " + label if label else "$", "#0b0f0c", "#0b0f0c"
        end = right
    font = "monospace" if style in ("pixel", "terminal") else "Verdana,DejaVu Sans,sans-serif"
    pad = 12 if big or style in ("gem", "banner", "cartridge", "ticket", "stamp") else 8
    iw = 21 if name else 0
    lt = width_of(label, size) if label else 0
    mt = width_of(message, size)
    lw = lt + iw + pad * 2 - (4 if name and not label else 0) if label or name else 0
    mw = mt + pad * 2
    if progress is not None:
        mw = max(mw, 70)
    w = lw + mw
    if style == "terminal":
        w += 8
    if style == "slant":
        mw, w = mw + 6, w + 6
    if style == "ticket":
        pad_x, w = 4, w + 8
    else:
        pad_x = 0
    if style == "sigil":
        h = 36
        lt, mt = width_of(label.upper(), 9), round(width_of(message, 14) * 1.12)
        lw, mw = 36, max(lt, mt) + 16
        w = lw + mw
    radius = {"flat": 3, "plastic": 4, "pill": h / 2, "neon": 4, "outline": 4}.get(style, 0)
    if q.get("radius"):
        if not re.fullmatch(r"\d{1,2}", q["radius"]):
            raise ValueError("radius is a number")
        radius = min(int(q["radius"]), h / 2)

    hollow = style in ("outline", "neon")
    fill = f"url(#g{uid})" if end != right else right
    text_color = color(q.get("textColor"), "") if q.get("textColor") else None
    left_text = text_color or (right if hollow else readable(left))
    right_text = text_color or (right if hollow else readable(right))
    base = y = h / 2 + (6 if style == "brick" else 4)
    if style == "terminal":
        left_text, right_text = text_color or "#8b949e", text_color or color(q.get("color"), theme[1])
        if readable(right_text) == "#ffffff":
            right_text = "#3fb950"
    defs = f'<clipPath id="c{uid}">{shape(style, w, h, radius)}</clipPath>'
    flow = ""
    if anim == "flow":
        if end == right:
            end, fill = left, f"url(#g{uid})"
        flow = f'<animate attributeName="x1" values="0;1;0" dur="4s" repeatCount="indefinite"/>'
    if end != right:
        defs += f'<linearGradient id="g{uid}"><stop stop-color="{right}"/><stop offset="1" stop-color="{end}"/>{flow}</linearGradient>'
    if style == "plastic":
        defs += f'<linearGradient id="p{uid}" x2="0" y2="1"><stop stop-color="#fff" stop-opacity=".25"/><stop offset="1" stop-opacity=".25"/></linearGradient>'

    if hollow:
        bg = f'<rect width="{w}" height="{h}" fill="#0d1117"/>' if style == "neon" else ""
        bg += f'<rect x=".75" y=".75" width="{w - 1.5}" height="{h - 1.5}" rx="{radius}" fill="none" stroke="{fill}" stroke-width="1.5"/>'
        if lw:
            bg += f'<rect x="{lw}" y="4" width="1" height="{h - 8}" fill="{right}"/>'
    elif style == "slant":
        bg = f'<rect width="{w}" height="{h}" fill="{fill}"/><path d="M0 0H{lw + 6}L{lw - 2} {h}H0z" fill="{left}"/>'
    elif style == "terminal":
        bg = f'<rect width="{w}" height="{h}" fill="{left}"/><rect x="{w - 8}" y="4" width="5" height="{h - 8}" fill="{right_text}"><animate attributeName="opacity" values="1;0" calcMode="discrete" dur="1s" repeatCount="indefinite"/></rect>'
    else:
        bg = f'<rect width="{lw + pad_x}" height="{h}" fill="{left}"/><rect x="{lw + pad_x}" width="{mw + pad_x}" height="{h}" fill="{fill}"/>'
    if progress is not None:
        bg += f'<rect x="{lw}" y="{h - 3}" width="{mw * progress / 100:g}" height="3" fill="{right_text}"/>'
        y = base - 1
    if style == "keycap":
        bg += f'<rect y="{h - 3}" width="{w}" height="3" fill="#000" opacity=".35"/>'
    if style == "cartridge":
        bg += "".join(f'<rect x="{x}" y="{h - 3}" width="3" height="3" fill="#ffd23f"/>' for x in range(6, w - 6, 6))
    if style == "plastic":
        bg += f'<rect width="{w}" height="{h}" fill="url(#p{uid})"/>'
    if style == "pixel":
        bg += "".join(f'<rect x="{x}" y="{h - 4}" width="{n}" height="4" opacity=".25"/>' for x, n in ((0, w),))

    def text(x, value, length, fill_color):
        if not value:
            return ""
        weight = ' font-weight="bold"' if big else ""
        return (f'<text x="{x:g}" y="{y:g}" fill="{fill_color}" textLength="{length}" lengthAdjust="spacingAndGlyphs"{weight}>'
                f'{escape(value)}</text>')

    content = (emblem(name, q, pad - 1, (h - 16) // 2 + (2 if style == "brick" else 0), 16, left_text) if name else "") + text(pad + iw, label, lt, left_text)
    content += text(lw + pad_x + (mw - mt) / 2, message, mt, right_text)
    if style == "sigil":
        content = "" if not name else emblem(name, q, 12, 8, 20, left_text) if name == "sigil" else emblem(name, q, 13, 10, 16, left_text)
        content += (f'<text x="{lw + 8}" y="14" font-size="9" opacity=".8" fill="{right_text}" textLength="{lt}">{escape(label.upper())}</text>'
                    f'<text x="{lw + 8}" y="29" font-size="14" font-weight="bold" fill="{right_text}" textLength="{mt}">{escape(message)}</text>')
    css = {"none": "", "pulse": ".a{animation:p 2s ease-in-out infinite}@keyframes p{50%{opacity:.55}}",
           "blink": ".a{animation:b 1.2s step-end infinite}@keyframes b{50%{opacity:.3}}",
           "float": ".a{animation:f 2s ease-in-out infinite}@keyframes f{50%{transform:translateY(-1.5px)}}", "flow": "",
           "shine": ".s{animation:s 2.8s linear infinite}@keyframes s{to{transform:translateX(%dpx)}}" % (w + 60)}[anim]
    for old, new in ((".a{", f".a{uid}{{"), (".s{", f".s{uid}{{")):
        css = css.replace(old, new)
    css = re.sub(r"(animation:|@keyframes )([pbfs])\b", rf"\g<1>\g<2>{uid}", css)
    if anim != "none":
        css += f"@media(prefers-reduced-motion:reduce){{.a{uid},.s{uid}{{animation:none}}}}"
    shine = f'<path class="s{uid}" d="M-30 0h14l-10 {h}h-14z" fill="#fff" opacity=".35"/>' if anim == "shine" else ""
    title = escape(f"{label}: {message}" if label else message)
    k = float(scale)
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{w * k:g}" height="{h * k:g}" viewBox="0 0 {w} {h}" role="img" aria-label="{title}">'
            f'<title>{title}</title><style>{css}</style><defs>{defs}</defs><g clip-path="url(#c{uid})">{bg}{shine}'
            f'<g class="a{uid}" font-family="{font}" font-size="{size}">{content}</g></g></svg>')

def stack(q):
    """Many presets in one image, wrapped into rows of `cols`."""
    ids = [i for i in q.pop("stack").split(",") if i]
    cols = q.pop("cols", "5")
    if not 0 < len(ids) <= 30 or not re.fullmatch(r"[1-9]|10", cols):
        raise ValueError("stack: 1 to 30 ids, cols 1 to 10")
    out, x, y, width, row = [], 0, 0, 0, 0
    for n, key in enumerate(ids):
        svg = badge({**q, "preset": key}, str(n))
        w, h = (float(v) for v in re.search(r'width="([\d.]+)" height="([\d.]+)"', svg).groups())
        if n and n % int(cols) == 0:
            x, y, row = 0, y + row + 4, 0
        out.append(svg.replace("<svg ", f'<svg x="{x:g}" y="{y:g}" ', 1))
        x, row = x + w + 4, max(row, h)
        width = max(width, x - 4)
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{width:g}" height="{y + row:g}">'
            + "".join(out) + "</svg>")
