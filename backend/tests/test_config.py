import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from app.core.config import Settings


class ConfigTests(unittest.TestCase):
    def test_debug_accepts_common_truthy_and_falsy_values(self) -> None:
        for value in ("true", "1", "yes", "on", "enabled", "dev", "debug"):
            with self.subTest(value=value):
                self.assertTrue(Settings(_env_file=None, debug=value).debug)

        for value in ("false", "0", "no", "off", "disabled", "prod", ""):
            with self.subTest(value=value):
                self.assertFalse(Settings(_env_file=None, debug=value).debug)

    def test_debug_rejects_unknown_values(self) -> None:
        with self.assertRaises(ValueError):
            Settings(_env_file=None, debug="perhaps")

    def test_forwarded_allow_ips_defaults_to_loopback_only(self) -> None:
        settings = Settings(_env_file=None)
        self.assertEqual(settings.forwarded_allow_ips, "127.0.0.1")


if __name__ == "__main__":
    unittest.main()
