import asyncio
from concurrent.futures import ThreadPoolExecutor
from datetime import datetime
import re

from ddgs import DDGS

_executor = ThreadPoolExecutor(max_workers=1)
_MAX_SNIPPET_CHARS = 500
_FRESHNESS_HINTS = ("current", "latest", "now", "today", "recent", "as of")


class WebSearchService:

    def __init__(self, enabled: bool = True) -> None:
        self._enabled = enabled

    async def search(self, query: str, max_results: int = 3) -> list[str]:
        if not self._enabled or not query:
            return []
        if any(hint in query.lower() for hint in _FRESHNESS_HINTS):
            query = f"{query} {datetime.now().year}"
        loop = asyncio.get_running_loop()
        results: list[dict] = await loop.run_in_executor(
            _executor, self._search_sync, query, max_results,
        )
        seen: set[str] = set()
        out: list[str] = []
        for r in results:
            body = re.sub(r"[\x00-\x1f\x7f]", " ", str(r.get("body") or ""))
            body = " ".join(body.split()).strip()
            if len(body) > _MAX_SNIPPET_CHARS:
                body = body[:_MAX_SNIPPET_CHARS - 3] + "..."
            if body and body not in seen:
                seen.add(body)
                out.append(f"• {body}")
        return out

    def _search_sync(self, query: str, max_results: int) -> list[dict]:
        try:
            with DDGS() as ddgs:
                return list(ddgs.text(query, max_results=max_results))
        except Exception:
            return []
