#!/usr/bin/env python3
"""Put a marker where a transcript tells listeners how things worked at the time.

A transcript keeps what was said. The one exception this module makes is a passage in which the
speaker tells the audience how to join, what it costs or what is on offer, when that arrangement is
no longer the one in force: read today, such a passage answers a present question with a past
arrangement. config/outdated-statements-policy.json lists every such passage by where it starts,
how many cues it covers and the SHA-256 of its words. The published copy carries one marker cue in
its place, and the words themselves are not kept anywhere in the release.

Reasoning about why something was arranged that way, dated recollections and other people's accounts
of their own experience are not listed and stay as they were said.

Without arguments this checks the release; with --apply it brings the published copies in line with
the policy and renews the bindings that pin each dialogue file.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import re
from pathlib import Path

from raw_turn_policy import REVIEWED, VOICE, digest, unknown_units, voice_labels

ROOT = Path(__file__).resolve().parents[1]
POLICY = "config/outdated-statements-policy.json"
DIALOGUES = "config/public-dialogue-policy.json"
VOICES = "config/audio-speaker-policy.json"
CUE = re.compile(r"\[(\d\d:\d\d:\d\d)\]\(https://[^)\s]+\) (.*)")
FIELDS = {"statement", "source_id", "path", "start", "end", "cues", "words_sha256", "marker", "decided", "basis"}
UNIT_FIELDS = {"first_unit", "last_unit"}
BEFORE = {"path", "sha256", "cue_count"}
# Guest podcast transcripts say of themselves that offers are kept as historical speech.
RETAINED_OFFERS = "prices and offers are retained as historical speech."
EXCEPT_LISTED = " The passages config/outdated-statements-policy.json lists are replaced by a marker."


def fingerprint(texts: list[str]) -> str:
    """What a record pins: the words of the passage, one cue to a line."""
    return hashlib.sha256("\n".join(texts).encode()).hexdigest()


def timecode(seconds: float) -> str:
    second = int(seconds)
    return f"{second // 3600:02}:{second % 3600 // 60:02}:{second % 60:02}"


def locate(cues: list[tuple[str, str]], record: dict) -> int | None:
    """Where the passage a record names begins, or None when its marker already stands there.

    cues are (timecode, words) in order. The passage is the one run of record["cues"] cues that starts
    at record["start"], ends at record["end"] and whose words carry the recorded fingerprint. Anything
    else, such as a transcript that was edited or a marker beside words that are still there, is an
    error: a passage is never left half replaced or replaced by guesswork.
    """
    size = record["cues"]
    runs = [i for i in range(len(cues) - size + 1)
            if fingerprint([words for _, words in cues[i:i + size]]) == record["words_sha256"]]
    marked = [i for i, (start, words) in enumerate(cues) if words == record["marker"] and start == record["start"]]
    if len(marked) == 1 and not runs:
        return None
    if (not marked and len(runs) == 1 and cues[runs[0]][0] == record["start"]
            and cues[runs[0] + size - 1][0] == record["end"]):
        return runs[0]
    raise ValueError(f"{record['path']}: the words at {record['start']} are not the ones the policy recorded")


def omit_cue_lines(text: str, records: list[dict]) -> str:
    """A timecoded Markdown transcript with each listed passage replaced by one marker line."""
    lines = text.split("\n")
    for record in records:
        found = [(i, CUE.fullmatch(line)) for i, line in enumerate(lines)]
        rows = [(i, match) for i, match in found if match]
        at = locate([(match.group(1), match.group(2)) for _, match in rows], record)
        if at is None:
            continue
        first, last = rows[at][0], rows[at + record["cues"] - 1][0]
        opening = lines[first]
        lines[first:last + 1] = [opening[:opening.index(") ") + 2] + record["marker"]]
    return "\n".join(lines)


def cue_count(text: str) -> int:
    return sum(bool(CUE.fullmatch(line)) for line in text.split("\n"))


def published(relative: str, text: str, root: Path = ROOT) -> str:
    """What a writer may publish at this path: its transcript with the listed passages replaced.

    A checkout without the policy has nothing listed; the release itself cannot lose the policy,
    because validate() reads it every time.
    """
    if not (root / POLICY).is_file():
        return text
    records = by_path(read_policy(root)["records"]).get(relative, [])
    return omit_cue_lines(text, records) if records else text


def omit_units(units: list[dict], records: list[dict]) -> list[dict]:
    """A dialogue's units with each listed passage replaced by one marker unit.

    The marker unit keeps the first unit's id and start and the last unit's end. It is nobody's
    speech, so it carries no speaker and no speech act.
    """
    kept = list(units)
    for record in records:
        at = locate([(timecode(unit["start_seconds"]), unit["text"]) for unit in kept], record)
        if at is None:
            if not any(unit["id"] == record["first_unit"] and unit["text"] == record["marker"] for unit in kept):
                raise ValueError(f"{record['path']}: the marker is not on the unit the policy recorded")
            continue
        run = kept[at:at + record["cues"]]
        if run[0]["id"] != record["first_unit"] or run[-1]["id"] != record["last_unit"]:
            raise ValueError(f"{record['path']}: the passage is not on the units the policy recorded")
        kept[at:at + record["cues"]] = [{
            "id": run[0]["id"], "start_seconds": run[0]["start_seconds"], "end_seconds": run[-1]["end_seconds"],
            "speaker_id": "unknown", "speaker_name": "", "speaker_status": "unresolved", "text": record["marker"]}]
    return kept


def read_policy(root: Path) -> dict:
    policy = json.loads((root / POLICY).read_text(encoding="utf-8"))
    records = policy.get("records")
    if (policy.get("schema_version") != 1 or not isinstance(records, list) or not isinstance(policy.get("superseded_bindings"), list)
            or any(not isinstance(policy.get(key), str) or not policy[key].strip() for key in ("purpose", "rule", "authorization"))):
        raise ValueError("the outdated statements policy is not in its recorded shape")
    seen = set()
    for record in records:
        dialogue = isinstance(record, dict) and str(record.get("path", "")).startswith("corpus/dialogues/")
        if (not isinstance(record, dict) or set(record) != (FIELDS | UNIT_FIELDS if dialogue else FIELDS)
                or any(not isinstance(record[key], str) or not record[key].strip() for key in FIELDS - {"cues"})
                or type(record["cues"]) is not int or record["cues"] < 1
                or not re.fullmatch(r"[0-9a-f]{64}", record["words_sha256"])
                or any(not re.fullmatch(r"\d\d:\d\d:\d\d", record[key]) for key in ("start", "end"))
                or not re.fullmatch(r"\d{4}-\d\d-\d\d", record["decided"])
                or not re.fullmatch(r"\[[^\[\]\n]+\]", record["marker"])
                or not re.fullmatch(r"corpus/(videos|english-translations|dialogues)/[A-Za-z0-9._-]+\.(md|json)", record["path"])
                or (record["path"], record["start"]) in seen):
            raise ValueError("an outdated statements record is not in its recorded shape")
        seen.add((record["path"], record["start"]))
    for row in policy["superseded_bindings"]:
        if (not isinstance(row, dict) or not BEFORE <= set(row) or not re.fullmatch(r"[0-9a-f]{64}", str(row["sha256"]))
                or type(row["cue_count"]) is not int or row["path"] not in {record["path"] for record in records}):
            raise ValueError("a superseded binding is not in its recorded shape")
    return policy


def by_path(records: list[dict]) -> dict[str, list[dict]]:
    grouped: dict[str, list[dict]] = {}
    for record in records:
        grouped.setdefault(record["path"], []).append(record)
    return grouped


def validate(root: Path, errors: list[str]) -> int:
    """Every listed passage stands as its marker in the release, in the original and in its translation."""
    try:
        policy = read_policy(root)
        grouped = by_path(policy["records"])
        for relative, records in grouped.items():
            path = root / relative
            if relative.endswith(".json"):
                units = json.loads(path.read_text(encoding="utf-8"))["units"]
                if omit_units(units, records) != units:
                    raise ValueError(f"{relative}: a listed passage is still in the published dialogue")
            elif omit_cue_lines(text := path.read_text(encoding="utf-8"), records) != text:
                raise ValueError(f"{relative}: a listed passage is still in the published transcript")
        # A translation never keeps a statement its original has dropped.
        translations = {row["source_video_id"]: row["corpus_path"] for row in map(json.loads, (
            root / "catalog/english-translations.jsonl").read_text(encoding="utf-8").splitlines()) if row.get("source_video_id")}
        for record in policy["records"]:
            other = translations.get(record["source_id"].removeprefix("youtube-"))
            if "/videos/" in record["path"] and other and not any(
                    row["statement"] == record["statement"] and row["cues"] == record["cues"] and row["start"] == record["start"]
                    for row in grouped.get(other, [])):
                raise ValueError(f"{other}: the translation has no record for {record['statement']}")
    except (OSError, ValueError, KeyError, TypeError) as error:
        errors.append(f"Outdated statements: {error}")
        return 0
    return len(policy["records"])


def write_json(path: Path, value, *, sort_keys: bool) -> None:
    path.write_text(json.dumps(value, ensure_ascii=False, sort_keys=sort_keys, indent=2) + "\n", encoding="utf-8")


def apply(root: Path) -> list[str]:
    """Bring the published copies in line with the policy; returns the paths that changed."""
    policy = read_policy(root)
    changed = []
    dialogues = json.loads((root / DIALOGUES).read_text(encoding="utf-8"))
    voices = json.loads((root / VOICES).read_text(encoding="utf-8"))
    catalogs = {name: [json.loads(line) for line in (root / name).read_text(encoding="utf-8").splitlines()]
                for name in ("catalog/videos.jsonl", "catalog/english-translations.jsonl")}
    for relative, records in by_path(policy["records"]).items():
        path = root / relative
        if relative.endswith(".md"):
            text = path.read_text(encoding="utf-8")
            result = omit_cue_lines(text, records)
            if result == text:
                continue
            path.write_text(result, encoding="utf-8")
            for rows in catalogs.values():
                for row in rows:
                    if row.get("corpus_path") == relative and "cue_count" in row:
                        row["cue_count"] = cue_count(result)
            changed.append(relative)
            continue
        data = json.loads(path.read_text(encoding="utf-8"))
        units = omit_units(data["units"], records)
        if units == data["units"]:
            continue
        data["units"] = units
        if "speaker_unresolved_cues" in data.get("quality", {}):
            data["quality"]["speaker_unresolved_cues"] = sum(unit["speaker_id"] == "unknown" for unit in units)
        if RETAINED_OFFERS in data.get("source_context", "") and EXCEPT_LISTED not in data["source_context"]:
            data["source_context"] = data["source_context"].replace(RETAINED_OFFERS, RETAINED_OFFERS + EXCEPT_LISTED)
        write_json(path, data, sort_keys=True)
        row = next(row for row in dialogues["records"] if row["corpus_path"] == relative)
        row["sha256"] = hashlib.sha256(path.read_bytes()).hexdigest()
        row["cue_count"] = len(units)
        if "review_units" in row:
            reviewed = {unit["id"] for unit in units if unit.get("speaker_status") == REVIEWED}
            row["review_units"] = [item for item in row["review_units"] if item["id"] in reviewed]
        voice = next((item for item in voices["records"] if item["video_id"] == row.get("video_id")), None)
        if voice:
            labelled = [unit for unit in units if unit.get("speaker_status") == VOICE]
            voice.update(unknown_units_sha256=digest(unknown_units(units)), labels_sha256=digest(voice_labels(units)),
                         counts={"yuzheng": sum(unit["speaker_id"] == "yuzheng" for unit in labelled),
                                 "guest": sum(unit["speaker_id"] != "yuzheng" for unit in labelled),
                                 "unresolved": sum(unit["speaker_id"] == "unknown" for unit in units)})
        changed.append(relative)
    if changed:
        write_json(root / VOICES, voices, sort_keys=False)
        dialogues["audio_attribution_policy"]["sha256"] = hashlib.sha256((root / VOICES).read_bytes()).hexdigest()
        write_json(root / DIALOGUES, dialogues, sort_keys=False)
        for name, rows in catalogs.items():
            (root / name).write_text("".join(json.dumps(row, ensure_ascii=False, sort_keys=True) + "\n" for row in rows), encoding="utf-8")
    return changed


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--apply", action="store_true", help="Replace the listed passages in the local release draft")
    args = parser.parse_args()
    if args.apply:
        print(json.dumps({"changed": apply(ROOT), "publication": "none"}, ensure_ascii=False))
    errors: list[str] = []
    count = validate(ROOT, errors)
    print(json.dumps({"records": count, "errors": errors}, ensure_ascii=False))
    if errors:
        raise SystemExit(1)


if __name__ == "__main__":
    main()
