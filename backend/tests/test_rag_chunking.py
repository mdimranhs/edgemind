from pathlib import Path
import sys
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from app.services.rag import RagService


class FakeEmbeddingModel:
    def encode(self, texts, show_progress_bar=False):
        return [[1.0, 0.0, 0.0] for _ in texts]


class RagChunkingTests(unittest.TestCase):
    def test_whitespace_only_document_produces_no_chunks(self) -> None:
        rag = RagService(model=FakeEmbeddingModel())
        self.assertEqual(rag._chunk("   \n\n\t"), [])


if __name__ == "__main__":
    unittest.main()
