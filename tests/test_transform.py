import importlib.util
import unittest
from datetime import datetime, timezone
from pathlib import Path

spec = importlib.util.spec_from_file_location("transform", Path(__file__).resolve().parents[1] / "plugin/transform.py")
transform = importlib.util.module_from_spec(spec)
spec.loader.exec_module(transform)


class TransformTests(unittest.TestCase):
    def test_public_posts(self):
        today = datetime.now(timezone.utc).isoformat()
        post = {"title": {"rendered": "Apple &amp; <em>Google</em>"}, "link": "https://example.com/story", "date": today, "date_gmt": today}
        result = transform.run({"trmnl": {"plugin_settings": {"custom_fields_values": {"site": "https://example.com/"}}},
                                "IDX_0": {"data": [post]}, "IDX_1": {"data": [post]}})
        self.assertEqual(result["posts"][0]["title"], "Apple & Google")
        self.assertEqual(result["today_count"], 1)
        self.assertEqual(result["week_count"], 1)
        self.assertEqual(len(result["days"]), 7)

    def test_empty_and_limit(self):
        result = transform.run({"trmnl": {"plugin_settings": {"custom_fields_values": {"site": "https://example.com"}}},
                                "IDX_0": [], "IDX_1": {"data": [{}] * 100}})
        self.assertTrue(result["sample_limited"])
        self.assertEqual(result["posts"], [])
