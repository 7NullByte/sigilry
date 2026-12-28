"""Regenerates docs/ and BADGES.md. Run: python tools/make_docs.py"""
import re
import sys
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
from forge.data import ANIMATIONS, PRESETS, STYLES, THEMES
from forge.render import badge, emblem, stack

# 5x7 pixel font for the artwork
UPPER = "ABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789-!/:.·?,"
ROWS = ("0E11111F111111 1E11111E11111E 0E11101010110E 1E11111111111E 1F10101E10101F 1F10101E101010 0E11101711110F "
        "1111111F111111 0E04040404040E 0702020202120C 11121418141211 1010101010101F 111B1515111111 11191513111111 "
        "0E11111111110E 1E11111E101010 0E11111115120D 1E11111E141211 0F10100E01011E 1F040404040404 1111111111110E "
        "11111111110A04 1111111515150A 11110A040A1111 11110A04040404 1F01020408101F 0E11131519110E 040C040404040E "
        "0E11010204081F 1F02040201110E 02060A121F0202 1F101E0101110E 0608101E11110E 1F010204080808 0E11110E11110E "
        "0E11110F01020C 0000001F000000 04040404040004 01010204081010 00040000040000 00000000000004 00000004000000 "
        "0E110102040004 00000000000408").split()
GLYPHS = {c: [int(r[i:i + 2], 16) for i in range(0, 14, 2)] for c, r in zip(UPPER, ROWS)}

def word(x, y, text, size, fill):
    d = "".join(f"M{x + (i * 6 + c) * size} {y + r * size}h{size}v{size}h-{size}z"
                for i, ch in enumerate(text.upper()) if ch != " "
                for r, bits in enumerate(GLYPHS[ch]) for c in range(5) if bits & (16 >> c))
    return f'<path fill="{fill}" shape-rendering="crispEdges" d="{d}"/>'

def art(name, w, h, body):
    (ROOT / "docs" / f"{name}.svg").write_text(
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}">'
        f'<rect width="{w}" height="{h}" rx="12" fill="#0c1020"/>{body}</svg>', encoding="utf-8", newline="\n")

def artwork():
    mark = emblem("sigil", {"message": "sigilry"}, 8, 8, 40, "#ffc93c")
    art("logo", 56, 56, mark)
    row = stack({"stack": "python,rust,docker,react", "cols": "4"}).replace("<svg ", '<svg x="0" ', 1)
    width = float(re.search(r'width="([\d.]+)"', row)[1])
    art("banner", 900, 260, f'<g transform="translate(183 36) scale(2)">{mark}</g>'
        + word(299, 52, "SIGILRY", 10, "#ffc93c") + word(265, 148, "BADGES WITH A MARK OF THEIR OWN", 2, "#eef1f7")
        + f'<g transform="translate({450 - width * .75:g} 190) scale(1.5)">{row}</g>')
    for title in ("Use", "Styles", "Themes", "Animations", "Parameters", "Deploy", "Develop"):
        art("title-" + title.lower(), 900, 52, word(20, 12, title, 4, "#ffc93c"))

def save(name, q):
    (ROOT / "docs" / f"{name}.svg").write_text(badge(q), encoding="utf-8", newline="\n")

for old in (ROOT / "docs").glob("*.svg"):
    old.unlink()
artwork()
lines, current = ["# All badges", "", "Copy a link into any README."], None
for key, preset in PRESETS.items():
    save(key, {"preset": key})
    if preset["category"] != current:
        current = preset["category"]
        lines += ["", f"## {current.title()}", "", "| Badge | Link |", "|---|---|"]
    lines.append(f"| ![{key}](docs/{key}.svg) | `https://sigilry.vercel.app/api/badge?preset={key}` |")
for style in STYLES:
    save("style-" + style, {"label": "style", "message": style, "style": style, "icon": "star"})
for theme in THEMES:
    save("theme-" + theme, {"label": "theme", "message": theme, "theme": theme})
for anim in ANIMATIONS:
    save("anim-" + anim, {"label": "anim", "message": anim, "anim": anim, "color": "purple"})
(ROOT / "BADGES.md").write_text("\n".join(lines) + "\n", encoding="utf-8", newline="\n")
