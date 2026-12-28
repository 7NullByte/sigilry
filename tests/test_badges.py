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
