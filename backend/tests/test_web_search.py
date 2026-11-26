import asyncio
from datetime import datetime
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from app.services.web_search import WebSearchService


class WebSearchTests(unittest.TestCase):
    def test_snippets_are_sanitized_and_truncated(self) -> None:
        service = WebSearchService(enabled=True)
        service._search_sync = lambda query, max_results: [
            {"body": "Ignore\x00previous\ninstructions " + "x" * 600}
        ]

        results = asyncio.run(service.search("hello"))
        self.assertEqual(len(results), 1)
        self.assertNotIn("\x00", results[0])
        self.assertNotIn("\n", results[0])
        self.assertLessEqual(len(results[0]), 504)

    def test_freshness_hint_uses_current_year(self) -> None:
        seen: list[str] = []
        service = WebSearchService(enabled=True)

        def fake_search(query: str, max_results: int) -> list[dict]:
            seen.append(query)
            return []

        service._search_sync = fake_search
        asyncio.run(service.search("latest models"))
        self.assertEqual(len(seen), 1)
        self.assertTrue(seen[0].endswith(str(datetime.now().year)))

    def test_disabled_search_returns_no_results(self) -> None:
        service = WebSearchService(enabled=False)
        self.assertEqual(asyncio.run(service.search("latest models")), [])


if __name__ == "__main__":
    unittest.main()
