"""Regression checks for campaign configuration and escaped rendering."""

import unittest
from pathlib import Path
from types import SimpleNamespace

from jinja2 import Environment, FileSystemLoader

from pennylane_sphinx_theme import setup
from pennylane_sphinx_theme.announcements import ANNOUNCEMENT_BANNER, normalize_banner


class AnnouncementTests(unittest.TestCase):
    def render(self, value):
        templates = Path(__file__).resolve().parents[1] / "pennylane_sphinx_theme"
        env = Environment(loader=FileSystemLoader(templates))
        return env.get_template("announcement.html").render(
            theme_announcement_banner=normalize_banner(value)
        )

    def test_explicit_disabled_values_survive_setup(self):
        for value in (False, {}, "", None):
            with self.subTest(value=value):
                options = {"announcement_banner": value}
                app = SimpleNamespace(
                    config={"html_theme_options": options}, add_html_theme=lambda *args: None
                )
                setup(app)
                self.assertEqual(options["announcement_banner"], {})
                self.assertNotIn('id="pennylane-banner"', self.render(value))

    def test_missing_option_uses_campaign(self):
        options = {}
        setup(
            SimpleNamespace(config={"html_theme_options": options}, add_html_theme=lambda *a: None)
        )
        self.assertEqual(options["announcement_banner"], ANNOUNCEMENT_BANNER)

    def test_disabled_or_empty_campaign_does_not_render(self):
        for value in ({"enabled": False, "body": ["Hidden"]}, {"body": []}):
            self.assertNotIn('id="pennylane-banner"', self.render(value))

    def test_copy_and_link_attributes_are_escaped(self):
        rendered = self.render(
            {
                "body": [
                    "<script>bad()</script>",
                    {
                        "type": "link",
                        "text": "<b>Subscribe</b>",
                        "href": 'https://example.com/?q=" onclick="bad()',
                        "isExternal": True,
                    },
                ]
            }
        )
        self.assertNotIn("<script>", rendered)
        self.assertNotIn("<b>", rendered)
        self.assertIn("&lt;script&gt;", rendered)
        self.assertIn('rel="noopener noreferrer"', rendered)
        self.assertIn("&#34;", rendered)

    def test_legacy_options_and_expiry(self):
        self.assertIn("Plain message", self.render("Plain message"))
        rendered = self.render(
            {
                "text": "Hello",
                "href": "https://example.com",
                "expiryDateTime": "2027-01-01T00:00:00Z",
            }
        )
        self.assertIn("Hello", rendered)
        self.assertIn('data-expiry-datetime="2027-01-01T00:00:00Z"', rendered)
        self.assertIn(">https://example.com</a>", rendered)


if __name__ == "__main__":
    unittest.main()
