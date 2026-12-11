import sys
import unittest
from pathlib import Path
from unittest.mock import patch

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
import knowledge
import search


class KnowledgeTests(unittest.TestCase):
    def test_works_use_registered_links_including_caption_only_bindings(self):
        rows = knowledge.works(ROOT)
        index = {e["url"]: w["work_id"] for w in rows for e in w["editions"]}
        self.assertEqual(len(index), sum(len(w["editions"]) for w in rows))
        for video in ("iWWtmsKmGgM", "YpaX8qJJwGc", "LZlbXApG60E"):
            self.assertEqual(index["https://www.youtube.com/watch?v=" + video], "youtube-LZlbXApG60E")
        self.assertEqual(index["https://www.superlinear.academy/c/recording/orca"], "youtube-LZlbXApG60E")
        self.assertIn("youtube-KpQwWNkyEsQ", index.values())
        self.assertTrue(all("&t=" not in url for url in index))

    def test_timeline_is_bound_to_specific_first_party_words(self):
        routes = {t["id"]: t["points"] for t in knowledge.claims(ROOT)}
        earlier, later = routes["ds-work"]
        self.assertEqual(earlier["timecode"], "00:04:36")
        self.assertLess(earlier["published_at"], later["published_at"])
        with self.assertRaises(ValueError):
            knowledge.bind(ROOT, {**earlier, "anchor": "No such statement"})
        docs = search.parse_markdown(ROOT / earlier["path"])
        with patch.object(search, "parse_markdown", return_value=docs + docs):
            with self.assertRaises(ValueError):
                knowledge.bind(ROOT, earlier)
        for doc in docs:
            doc.speaker_id = "unknown"
        with patch.object(search, "parse_markdown", return_value=docs):
            with self.assertRaises(ValueError):
                knowledge.bind(ROOT, earlier)
