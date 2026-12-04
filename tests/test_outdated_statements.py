from __future__ import annotations

import json
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))

import outdated_statements as MODULE  # noqa: E402


def line(time: str, words: str) -> str:
    hours, minutes, seconds = map(int, time.split(":"))
    return f"[{time}](https://www.youtube.com/watch?v=example0000&t={hours * 3600 + minutes * 60 + seconds}s) {words}"


def transcript(*cues: tuple[str, str]) -> str:
    return "# 标题\n\n" + "\n\n".join(line(time, words) for time, words in cues) + "\n"


def record(words: list[str], **fields) -> dict:
    return {"statement": "example", "source_id": "youtube-example0000", "path": "corpus/videos/example.md",
            "start": "00:00:05", "end": "00:00:09", "cues": len(words), "words_sha256": MODULE.fingerprint(words),
            "marker": "[这里讲的是当时的办法，已省略]", "decided": "2026-12-04", "basis": "example", **fields}


def unit(number: int, start: float, words: str, speaker: str = "yuzheng") -> dict:
    named = {"speaker_id": speaker, "speaker_name": "立正", "speaker_status": "reviewed-source-attribution", "speech_act": "statement"}
    unknown = {"speaker_id": "unknown", "speaker_name": "", "speaker_status": "unresolved"}
    return {"id": f"episode#cue-{number}", "start_seconds": start, "end_seconds": start + 2.0, "text": words,
            **(unknown if speaker == "unknown" else named)}


class OutdatedStatementTests(unittest.TestCase):
    # A transcript keeps what was said. A passage that tells the audience how to join or what it costs, when that
    # is no longer how it works, is replaced by one marker cue; the policy names the passage by its start, its
    # length and the fingerprint of its words (decided 2026-12-04).
    CUES = (("00:00:03", "这是一个社区"), ("00:00:05", "加入方法"), ("00:00:07", "交一笔入门费"),
            ("00:00:09", "就可以进来"), ("00:00:12", "里面有很多项目"))

    def test_a_listed_passage_becomes_one_marker_line_where_it_started(self):
        rule = record(["加入方法", "交一笔入门费", "就可以进来"])
        result = MODULE.omit_cue_lines(transcript(*self.CUES), [rule])
        self.assertEqual(result, transcript(("00:00:03", "这是一个社区"), ("00:00:05", rule["marker"]), ("00:00:12", "里面有很多项目")))
        self.assertEqual(MODULE.cue_count(result), 3)
        # Applying the policy again changes nothing.
        self.assertEqual(MODULE.omit_cue_lines(result, [rule]), result)

    def test_words_that_are_not_the_recorded_ones_stop_the_replacement(self):
        edited = transcript(*(cue if cue[0] != "00:00:07" else ("00:00:07", "交两笔入门费") for cue in self.CUES))
        rule = record(["加入方法", "交一笔入门费", "就可以进来"])
        with self.assertRaisesRegex(ValueError, "not the ones the policy recorded"):
            MODULE.omit_cue_lines(edited, [rule])
        # The right words at another moment are not the recorded passage either.
        with self.assertRaisesRegex(ValueError, "not the ones the policy recorded"):
            MODULE.omit_cue_lines(transcript(*self.CUES), [{**rule, "start": "00:00:03"}])
        with self.assertRaisesRegex(ValueError, "not the ones the policy recorded"):
            MODULE.omit_cue_lines(transcript(*self.CUES), [{**rule, "end": "00:00:12"}])

    def test_a_marker_beside_the_words_it_replaces_is_refused(self):
        rule = record(["加入方法", "交一笔入门费", "就可以进来"])
        both = transcript(("00:00:05", rule["marker"]), *self.CUES)
        with self.assertRaisesRegex(ValueError, "not the ones the policy recorded"):
            MODULE.omit_cue_lines(both, [rule])

    def test_a_dialogue_passage_becomes_one_unit_that_is_nobodys_speech(self):
        units = [unit(1, 3.0, "这是一个社区"), unit(2, 5.0, "加入方法"), unit(3, 7.0, "交一笔入门费"),
                 unit(4, 9.0, "就可以进来"), unit(5, 12.0, "里面有很多项目")]
        rule = record(["加入方法", "交一笔入门费", "就可以进来"], path="corpus/dialogues/episode.json",
                      first_unit="episode#cue-2", last_unit="episode#cue-4")
        result = MODULE.omit_units(units, [rule])
        self.assertEqual(result, [units[0], {"id": "episode#cue-2", "start_seconds": 5.0, "end_seconds": 11.0,
                                             "speaker_id": "unknown", "speaker_name": "", "speaker_status": "unresolved",
                                             "text": rule["marker"]}, units[4]])
        self.assertEqual(MODULE.omit_units(result, [rule]), result)
        with self.assertRaisesRegex(ValueError, "not on the units the policy recorded"):
            MODULE.omit_units(units, [{**rule, "last_unit": "episode#cue-5"}])
        with self.assertRaisesRegex(ValueError, "not the ones the policy recorded"):
            MODULE.omit_units([*units[:2], unit(3, 7.0, "交两笔入门费"), *units[3:]], [rule])

    def test_the_release_follows_the_policy(self):
        errors: list[str] = []
        policy = MODULE.read_policy(ROOT)
        self.assertEqual(MODULE.validate(ROOT, errors), len(policy["records"]))
        self.assertEqual(errors, [])
        for relative, records in MODULE.by_path(policy["records"]).items():
            text = (ROOT / relative).read_text(encoding="utf-8")
            for rule in records:
                self.assertEqual(text.count(rule["marker"]) >= 1, True, relative)
        # Each dialogue file whose text changed has its earlier bindings on record.
        dialogues = {rule["path"] for rule in policy["records"] if rule["path"].endswith(".json")}
        self.assertEqual({row["path"] for row in policy["superseded_bindings"]}, dialogues)
        current = {row["corpus_path"]: row for row in json.loads((ROOT / MODULE.DIALOGUES).read_text(encoding="utf-8"))["records"]}
        for row in policy["superseded_bindings"]:
            self.assertNotEqual(current[row["path"]]["sha256"], row["sha256"])
            self.assertEqual(current[row["path"]]["cue_count"],
                             row["cue_count"] - sum(rule["cues"] - 1 for rule in policy["records"] if rule["path"] == row["path"]))

    def test_a_translation_has_a_record_for_every_statement_its_original_dropped(self):
        policy = MODULE.read_policy(ROOT)
        translated = {row["source_video_id"]: row["corpus_path"] for row in map(json.loads, (
            ROOT / "catalog/english-translations.jsonl").read_text(encoding="utf-8").splitlines())}
        originals = [rule for rule in policy["records"] if "/videos/" in rule["path"]
                     and rule["source_id"].removeprefix("youtube-") in translated]
        self.assertTrue(originals)
        for rule in originals:
            other = translated[rule["source_id"].removeprefix("youtube-")]
            self.assertTrue(any(row["path"] == other and row["statement"] == rule["statement"] and row["cues"] == rule["cues"]
                                and row["start"] == rule["start"] for row in policy["records"]), rule["statement"])

    def test_a_writer_publishes_the_marker_not_the_words(self):
        # refresh_video_transcripts.py and import_english_translations.py pass their text through published().
        policy = MODULE.read_policy(ROOT)
        rule = next(rule for rule in policy["records"] if rule["path"].endswith(".md"))
        text = (ROOT / rule["path"]).read_text(encoding="utf-8")
        self.assertEqual(MODULE.published(rule["path"], text), text)
        self.assertEqual(MODULE.published("corpus/videos/not-listed.md", "原样"), "原样")


if __name__ == "__main__":
    unittest.main()
