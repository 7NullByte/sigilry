import hashlib
import re
from datetime import date
from html import escape
from . import library
from .data import ICONS, PRESETS, THEMES, STYLES, COMPACT_STYLES, ANIMATIONS, FONTS, GLYPHS, ICON_STYLES, LOGOS, KEYWORDS, FALLBACK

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

def pixels(rows, width, x, y, sx, sy, fill):
    d = "".join(f"M{x + c * sx:g} {y + r * sy:g}h{sx:g}v{sy:g}h-{sx:g}z"
                for r, row in enumerate(rows) for c in range(width) if row & (1 << (width - 1 - c)))
    return f'<path fill="{fill}" shape-rendering="crispEdges" d="{d}"/>'

def smooth(rows, width, x, y, s, fill):
    """The same bitmap with diagonal edges instead of stair steps."""
    def on(r, c):
        return 0 <= r < len(rows) and 0 <= c < width and bool(rows[r] >> (width - 1 - c) & 1)
    d, h = "", s / 2
    for r in range(len(rows)):
        for c in range(width):
            for dx, dy in ((-1, -1), (1, -1), (-1, 1), (1, 1)):
                side, vert, full = on(r, c + dx), on(r + dy, c), on(r, c)
                cx, cy = x + c * s + h, y + r * s + h
                if full and (side or vert):
                    d += f"M{cx:g} {cy:g}h{dx * h:g}v{dy * h:g}h{-dx * h:g}z"
                elif full or (side and vert):
                    a, b = f"{cx + dx * h:g} {cy:g}", f"{cx:g} {cy + dy * h:g}"
                    tip = f"{cx:g} {cy:g}" if full else f"{cx + dx * h:g} {cy + dy * h:g}"
                    d += f"M{a}L{b}L{tip}z"
    return f'<path fill="{fill}" d="{d}"/>'

def custom_rows(value):
    """Your own icon: 16 hex digits make 8x8, 64 make 16x16."""
    if not re.fullmatch(r"[0-9a-fA-F]{16}|[0-9a-fA-F]{64}", value):
        raise ValueError("px is 16 or 64 hex digits")
    step = 2 if len(value) == 16 else 4
    return [int(value[i:i + step], 16) for i in range(0, len(value), step)]

def is_smooth(q):
    """style=icon is smooth, icon-pixel is pixels, every other style follows iconStyle."""
    style = q.get("style")
    return style == "icon" or (style != "icon-pixel" and q.get("iconStyle") == "smooth")

def emblem(kind, q, x, y, size, fill):
    """Pixel icon, your own drawing, pixel initials, or a mirrored sigil unique to the text."""
    seed = str(q.get("message") or q.get("label") or "sigil")
    if kind == "custom":
        rows = custom_rows(q["px"])
        if is_smooth(q):
            return smooth(rows, len(rows), x, y, size / len(rows), fill)
        return pixels(rows, len(rows), x, y, size / len(rows), size / len(rows), fill)
    if kind in ICONS and is_smooth(q):
        return smooth(ICONS[kind], 8, x, y, size / 8, fill)
    if kind == "mono":
        letters = (q.get("mono") or "".join(c for c in seed if c.isalnum() or c in "+#")[:2])[:3]
        if letters and all(c in GLYPHS for c in letters.upper()):
            n = len(letters)
            sx, sy, gap = (2 if n == 1 else 1), 2, 1
            rows = [0] * 7
            for c in letters.upper():
                rows = [(row << (5 + gap)) | (GLYPHS[c][k] << gap) for k, row in enumerate(rows)]
            rows = [row >> gap for row in rows]
            cols = n * 6 - gap
            return pixels(rows, cols, x + (size - cols * sx) // 2, y + (size - 7 * sy) // 2, sx, sy, fill)
        return (f'<text x="{x + size / 2:g}" y="{y + size * .82:g}" text-anchor="middle" font-weight="bold" '
                f'font-size="{size * .7:g}" fill="{fill}">{escape(letters)}</text>')
    if kind == "logo":
        logo = library.get(q["preset"])
        href = library.smooth(q["preset"]) if is_smooth(q) else logo["pix"]
        tile = (f'<rect x="{x - 2:g}" y="{y - 2:g}" width="{size + 4}" height="{size + 4}" rx="3" fill="#f4f5fa"/>'
                if logo["dark"] and q.get("style") not in ICON_STYLES and q.get("background") != "none" else "")
        return f'{tile}<image href="{href}" x="{x:g}" y="{y:g}" width="{size}" height="{size}"/>'
    if kind != "sigil":
        return pixels(ICONS[kind], 8, x, y, size / 8, size / 8, fill)
    bits = int.from_bytes(hashlib.sha256(seed.lower().encode()).digest()[:4], "big") | 1 << 12
    px = size / 5
    d = "".join(f"M{x + c * px:g} {y + row * px:g}h{px:g}v{px:g}h-{px:g}z"
                for row in range(5) for c in range(5) if bits >> (row * 3 + min(c, 4 - c)) & 1)
    return f'<path fill="{fill}" d="{d}"/>'

def number(q, key, default, low, high):
    value = q.get(key)
    if value in (None, ""):
        return default
    if not re.fullmatch(r"\d{1,4}(\.\d{1,2})?", str(value)) or not low <= float(value) <= high:
        raise ValueError(f"{key} is {low} to {high}")
    return float(value)

def shape(style, w, h, radius):
    m = h / 2
    if style == "icon":
        return f'<rect width="{w}" height="{h}" rx="{radius or 8}"/>'
    if style == "icon-pixel":
        return f'<path d="M4 0H{w-4}V2H{w-2}V4H{w}V{h-4}H{w-2}V{h-2}H{w-4}V{h}H4V{h-2}H2V{h-4}H0V4H2V2H4z"/>'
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

def name_is_logo(q):
    return (q.get("icon") == "logo" and not q.get("px") and library.get(q.get("preset")) is not None
            and not library.get(q["preset"])["white"])  # white logos keep the colored background

def plain(text):
    return re.sub(r"[^a-z0-9+#]", "", str(text).lower())

def guess(label, message):
    """(icon, logo id) picked from the badge text, so the sigil is only drawn when asked for."""
    words = re.findall(r"[a-z0-9]+", f"{message} {label}".lower())
    for word in [plain(message), plain(label), *(w for w in words if len(w) > 3)]:
        if word in LOGOS:
            return "logo", word
    for word in words:
        if word in KEYWORDS or word in ICONS:
            return KEYWORDS.get(word, word), None
    return FALLBACK[sum(map(ord, f"{label}{message}")) % len(FALLBACK)], None

def badge(q, uid=""):
    preset = {}
    if q.get("preset"):
        preset = PRESETS.get(q["preset"]) or (library.preset(q["preset"]) if q["preset"] in library.ICONS else None)
        if not preset:
            raise ValueError("unknown preset")
    q = {**preset, **{k: v for k, v in q.items() if v != ""}}
    style = choose(q, "style", STYLES, "sigil")
    choose(q, "iconStyle", ("pixel", "smooth"), "pixel")
    anim = choose(q, "anim", ANIMATIONS, "none")
    theme = THEMES[choose(q, "theme", THEMES, "classic")]
    label, message = str(q.get("label", ""))[:40], str(q.get("message", "badge"))[:60]
    if style in ICON_STYLES and name_is_logo(q):
        q = {"color": "f4f5fa", **q, **({"color": "f4f5fa"} if q.get("color") == preset.get("color") else {})}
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
    if name and name not in ("none", "mono", "sigil", "logo") and name not in ICONS:
        raise ValueError("unknown icon")
    if q.get("px"):
        custom_rows(q["px"])
        name = name if name == "none" else "custom"
    elif name == "custom":
        raise ValueError("add px=")
    if name == "logo" and library.get(q.get("preset")) is None:
        raise ValueError("no logo for this badge")
    if not name and (style == "sigil" or style in ICON_STYLES):
        name, found = guess(label, message)
        if found:
            q = {**q, "preset": found}
    name = None if name == "none" else name

    case = choose(q, "case", ("normal", "upper", "lower"), "normal")
    if case != "normal":
        label, message = getattr(label, case)(), getattr(message, case)()
    bold = choose(q, "bold", ("0", "1"), "0") == "1"
    speed = number(q, "speed", 1, .25, 4)
    border = number(q, "borderWidth", 1.5 if q.get("border") else 0, 0, 4)
    extra_pad = int(number(q, "pad", 0, 0, 24))

    q = {**q, "message": message}
    big = style in ("big", "pixel")
    h, size = (28, 11) if big else (20, 11) if style in COMPACT_STYLES else (24, 11)
    if big:
        label, message = label.upper(), message.upper()
    if style == "brick":
        h = 24
    if style == "terminal":
        label, left, right = "$ " + label if label else "$", "#0b0f0c", "#0b0f0c"
        end = right
    font = FONTS[choose(q, "font", FONTS, "mono" if style in ("pixel", "terminal") else "sans")]
    pad = 12 if big or style in ("gem", "banner", "cartridge", "ticket", "stamp") else 8
    pad += extra_pad
    iw = 21 if name else 0
    lt = width_of(label, size) if label else 0
    mt = width_of(message, size)
    if bold or big:
        lt, mt = round(lt * 1.1), round(mt * 1.1)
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
        lw, mw = 36 if name else 0, max(lt, mt) + 16 + extra_pad * 2
        if not name:
            lw = 8
        w = lw + mw
    if style in ICON_STYLES:
        w = h = mw = 32
        lw = 0
        name = name or guess(label, message)[0]
    radius = {"flat": 3, "plastic": 4, "pill": h / 2, "neon": 4, "outline": 4}.get(style, 0)
    custom_radius = None
    if q.get("radius"):
        if not re.fullmatch(r"\d{1,2}", q["radius"]):
            raise ValueError("radius is a number")
        radius = custom_radius = min(int(q["radius"]), h / 2)

    hollow = style in ("outline", "neon")
    fill = f"url(#g{uid})" if end != right else right
    text_color = color(q.get("textColor"), "") if q.get("textColor") else None
    left_text = color(q.get("labelTextColor"), "") if q.get("labelTextColor") else text_color or (right if hollow else readable(left))
    right_text = text_color or (right if hollow else readable(right))
    if q.get("labelGradient"):
        left_end = color(q["labelGradient"], left)
    else:
        left_end = left
    base = y = h / 2 + (6 if style == "brick" else 4)
    if style == "terminal":
        left_text, right_text = text_color or "#8b949e", text_color or color(q.get("color"), theme[1])
        if readable(right_text) == "#ffffff":
            right_text = "#3fb950"
    defs = f'<clipPath id="c{uid}">{shape(style, w, h, radius)}</clipPath>'
    if left_end != left and not hollow:
        defs += f'<linearGradient id="l{uid}"><stop stop-color="{left}"/><stop offset="1" stop-color="{left_end}"/></linearGradient>'
        left = f"url(#l{uid})"
    flow = ""
    if anim == "flow":
        if end == right:
            end, fill = color(q.get("labelColor"), theme[0]), f"url(#g{uid})"
        flow = f'<animate attributeName="x1" values="0;1;0" dur="{4 / speed:g}s" repeatCount="indefinite"/>'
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

    clear = choose(q, "background", ("default", "none"), "default") == "none"
    if clear:
        # keep only the progress bar; text takes colors that read on light and dark pages
        bg = (f'<rect x="{lw}" y="{h - 3}" width="{mw * progress / 100:g}" height="3" fill="{right}"/>'
              if progress is not None else "")
        left_text = color(q["labelTextColor"], "") if q.get("labelTextColor") else text_color or "#8b949e"
        right_text = text_color or right
    icon_color = color(q["iconColor"], "") if q.get("iconColor") else (right if clear and style in ICON_STYLES else left_text)

    def text(x, value, length, fill_color):
        if not value:
            return ""
        weight = ' font-weight="bold"' if big or bold else ""
        return (f'<text x="{x:g}" y="{y:g}" fill="{fill_color}" textLength="{length}" lengthAdjust="spacingAndGlyphs"{weight}>'
                f'{escape(value)}</text>')

    content = (emblem(name, q, pad - 1, (h - 16) // 2 + (2 if style == "brick" else 0), 16, icon_color) if name else "") + text(pad + iw, label, lt, left_text)
    content += text(lw + pad_x + (mw - mt) / 2, message, mt, right_text)
    if style == "sigil":
        content = "" if not name else emblem(name, q, 12, 8, 20, icon_color) if name == "sigil" else emblem(name, q, 13, 10, 16, icon_color)
        content += (f'<text x="{lw + 8}" y="14" font-size="9" opacity=".8" fill="{right_text}" textLength="{lt}">{escape(label.upper())}</text>'
                    f'<text x="{lw + 8}" y="29" font-size="14" font-weight="bold" fill="{right_text}" textLength="{mt}">{escape(message)}</text>')
    if style in ICON_STYLES and clear:  # no tile, so the icon uses the whole image
        if style == "icon" and name not in ("sigil", "mono", "logo"):
            rows = custom_rows(q["px"]) if name == "custom" else ICONS[name]
            n = 8 if name != "custom" else len(rows)
            content = smooth(rows, n, 0, 0, 32 / n, icon_color)
        else:
            content = emblem(name, q, 0, 0, 32, icon_color)
    elif style in ICON_STYLES:
        if style == "icon" and name not in ("sigil", "mono", "logo"):
            rows = custom_rows(q["px"]) if name == "custom" else ICONS[name]
            n = 8 if name != "custom" else len(rows)
            content = smooth(rows, n, 6, 6, 20 / n, icon_color)
        else:
            content = emblem(name, q, 6 if name == "logo" else 8, 6 if name == "logo" else 8, 20 if name == "logo" else 16, icon_color)
    def loop(attribute, values, seconds, extra=""):
        tag = "animateTransform" if attribute == "transform" else "animate"
        return f'<{tag} attributeName="{attribute}" values="{values}" dur="{seconds / speed:g}s" repeatCount="indefinite"{extra}/>'

    motion = {"pulse": lambda: loop("opacity", "1;0.35;1", 1.8),
              "blink": lambda: loop("opacity", "1;0.2", 1.2, ' calcMode="discrete"'),
              "float": lambda: loop("transform", "0 0;0 -2;0 0;0 2;0 0", 2, ' type="translate"'),
              "bounce": lambda: loop("transform", "0 0;0 -3;0 0;0 -1;0 0", 1.2, ' type="translate"'),
              "shake": lambda: loop("transform", "0 0;-2 0;2 0;-1 0;0 0", .6, ' type="translate"'),
              "jump": lambda: loop("transform", "0 0;0 -5;0 0;0 0", 1, ' type="translate"'),
              "slide": lambda: loop("transform", "-4 0;4 0;-4 0", 2.4, ' type="translate"'),
              "flash": lambda: loop("opacity", "1;0;1;0;1;1;1;1", 1.6, ' calcMode="discrete"')}.get(anim, lambda: "")()
    shine = (f'<path d="M-30 0h14l-10 {h}h-14z" fill="#fff" opacity=".4">'
             f'{loop("transform", f"0 0;{w + 60} 0", 2.4, chr(32) + chr(116) + "ype=" + chr(34) + "translate" + chr(34))}</path>') if anim == "shine" and not clear else ""
    frame = ""
    if border:
        stroke = color(q.get("border"), "ffffff")
        frame = shape(style, w, h, radius).replace("/>", f' fill="none" stroke="{stroke}" stroke-width="{border * 2:g}"/>')
    if custom_radius is not None:
        defs += f'<clipPath id="r{uid}"><rect width="{w}" height="{h}" rx="{custom_radius}"/></clipPath>'
        if frame:
            frame += f'<rect width="{w}" height="{h}" rx="{custom_radius}" fill="none" stroke="{stroke}" stroke-width="{border * 2:g}"/>'
    title = escape(f"{label}: {message}" if label else message)
    k = float(scale)
    body = f'<g clip-path="url(#c{uid})">{bg}{shine}<g font-family="{font}" font-size="{size}">{content}{motion}</g>{frame}</g>'
    if custom_radius is not None:
        body = f'<g clip-path="url(#r{uid})">{body}</g>'
    # exact pixels win over scale; one side alone keeps the proportions
    wide, tall = (number(q, n, 0, 8, 1200) if q.get(n) else 0 for n in ("width", "height"))
    out_w = wide or (tall * w / h if tall else w * k)
    out_h = tall or (wide * h / w if wide else h * k)
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{round(out_w, 2):g}" height="{round(out_h, 2):g}" viewBox="0 0 {w} {h}" role="img" aria-label="{title}">'
            f'<title>{title}</title><defs>{defs}</defs>{body}</svg>')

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
