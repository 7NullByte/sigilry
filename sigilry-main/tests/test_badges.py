import unittest
import xml.etree.ElementTree as ET
from unittest.mock import patch

from forge import github
from forge.data import ANIMATIONS, ICONS, PRESETS, STYLES, THEMES
from forge.render import badge
from forge.service import respond


class BadgeTests(unittest.TestCase):
    def test_every_option_is_valid_svg(self):
        for key, values in (("preset", PRESETS), ("style", STYLES), ("theme", THEMES), ("icon", ICONS), ("anim", ANIMATIONS)):
            for value in values:
                ET.fromstring(badge({key: value}))

    def test_text_is_escaped(self):
        svg = badge({"label": "<script>", "message": '"&'})
        ET.fromstring(svg)
        self.assertNotIn("<script>", svg)

    def test_bad_input_is_rejected(self):
        for q in ({"color": 'red"/>'}, {"style": "x"}, {"progress": "101"}, {"scale": "99"}, {"preset": "nope"}):
            with self.assertRaises(ValueError):
                badge(q)

    def test_github_value_and_outage(self):
        with patch.object(github, "get", return_value={"stargazers_count": 7}):
            self.assertIn("stars: 7", respond("github=stars&repo=a/b")[1])
        with patch.object(github, "get", side_effect=OSError):
            self.assertIn("unavailable", respond("github=stars&repo=a/b")[1])

    def test_repo_path_cannot_escape(self):
        with self.assertRaises(ValueError):
            respond("github=stars&repo=a/..")

    def test_stack_and_new_types(self):
        for style in STYLES:
            svg = respond(f"stack=python,rust,aws&cols=2&style={style}")[1]
            ET.fromstring(svg)
            self.assertIn('id="c2"', svg)
        for query in ("level=3", "rating=5", "until=2030-01-01", "icon=sigil&anim=flow"):
            ET.fromstring(respond(query)[1])
        for query in ("level=9", "until=soon", "stack=nope"):
            with self.assertRaises(ValueError):
                respond(query)

    def test_icons_land_on_whole_pixels(self):
        for style in (s for s in STYLES if s != "icon"):
            svg = badge({"style": style, "icon": "star", "label": "a"})
            path = svg.split('shape-rendering="crispEdges" d="')[1].split('"')[0]
            self.assertNotIn(".", path, style)

    def test_personalization(self):
        for style in STYLES:
            ET.fromstring(badge({"preset": "aws", "style": style, "iconColor": "ffc93c", "border": "red",
                                 "radius": "6", "labelGradient": "blue", "font": "serif", "bold": "1",
                                 "case": "upper", "pad": "6", "anim": "float", "speed": "2"}))
            ET.fromstring(badge({"style": style, "px": "ff" * 32}))
        for q in ({"px": "zz"}, {"speed": "9"}, {"font": "x"}, {"icon": "custom"}):
            with self.assertRaises(ValueError):
                badge(q)

    def test_animations_do_not_depend_on_css(self):
        for anim in ANIMATIONS[1:]:
            svg = badge({"anim": anim})
            self.assertIn("<animate", svg, anim)
            self.assertNotIn("prefers-reduced-motion", svg)
