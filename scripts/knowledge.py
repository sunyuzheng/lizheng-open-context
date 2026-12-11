"""Materialize navigation, never rewrite text, attribution, rights or timelines."""
from __future__ import annotations

import hashlib
import json
import re
from urllib.parse import urlsplit

import search


def rows(root, name):
    return list(map(json.loads, (root / f"catalog/{name}.jsonl").read_text().splitlines()))


def works(root):
    videos = rows(root, "videos")
    posts = rows(root, "community-posts")
    by_url = {r["url"]: r for r in videos + posts}
    by_id = {r["id"]: r for r in videos + posts}
    groups, owners = {}, {}

    def add(identity, url, title, kind):
        if urlsplit(url).scheme != "https" or not urlsplit(url).hostname:
            raise ValueError("Invalid edition URL")
        if owners.setdefault(url, identity) != identity:
            raise ValueError(f"Conflicting work for {url}")
        group = groups.setdefault(identity, {})
        row = by_url.get(url, {})
        group.setdefault(url, dict(url=url, title=row.get("title", title), kind=kind,
                                   access=row.get("source_visibility") or "unknown"))

    for a in rows(root, "guest-appearances"):
        for edition in [a, *a.get("source_versions", [])]:
            add(a["id"], edition["url"], a["title"], "edition")
        if a.get("companion_source_id"):
            companion = by_id[a["companion_source_id"]]
            add(a["id"], companion["url"], companion["title"], "companion")
    for link in json.loads((root / "config/work-links.json").read_text()):
        if not link["basis"].strip() or not link["versions"]:
            raise ValueError("Unverified work link")
        for source in [link["primary"], *link["versions"]]:
            r = by_id[source]
            add(link["primary"], r["url"], r["title"], "edition" if source.startswith("youtube-") else "companion")
    policy = json.loads((root / "config/public-dialogue-policy.json").read_text())
    parents = {r["video_id"]: r["parent_binding"]["parent_url"]
               for r in policy["records"] if r.get("programme_type") == "short" and r.get("parent_binding")}
    for v in videos:
        family = parents.get(v["video_id"], v.get("source_family", v["url"]))
        if v.get("source_family") and v["source_family"] != family:
            raise ValueError("Conflicting parent for " + v["id"])
        if family == v["url"]:
            continue
        if family in groups:
            identity = family
        else:
            parent = by_url[family]
            identity = owners.get(family, parent["id"])
            add(identity, family, parent["title"], "edition")
        add(identity, v["url"], v["title"], "clip" if v.get("video_format") == "short" else "edition")
    return [{"work_id": identity, "editions": list(group.values())}
            for identity, group in sorted(groups.items()) if len(group) > 1]


def bind(root, point):
    """Only first-party, licensed, single-speaker/author windows with a unique literal anchor."""
    path = root / point["path"]
    if not re.fullmatch(r"corpus/(videos|community-posts)/[\w.-]+\.md", point["path"]) or path.is_symlink():
        raise ValueError("Invalid claim path")
    anchor = point["anchor"]
    if not 10 <= len(anchor) <= 180 or not point["scope"].strip():
        raise ValueError("Missing claim anchor or scope")
    matches = [(d, match.start()) for d in search.parse_markdown(path) for match in re.finditer(re.escape(anchor), d.text)]
    if len(matches) != 1:
        raise ValueError(f"Ambiguous or missing claim anchor in {path.name}")
    doc, pos = matches[0]
    if not (doc.data_layer == "raw" and doc.author == "Yuzheng Sun" and doc.license == "CC-BY-4.0"
            and doc.content_status == "current" and doc.rights_scope == "first-party"
            and doc.yuzheng_stance_weight in {"direct", "direct-with-quotation-boundaries"}
            and (doc.content_origin == "yuzheng-published-text" or
                 (doc.content_origin == "yuzheng-spoken-source" and doc.speaker_id == "yuzheng"
                  and doc.speaker_classification == "solo-yuzheng" and doc.speaker_status == "reviewed-source-attribution"))):
        raise ValueError("Claim needs attributable primary evidence")
    times = re.findall(r"(?m)^(\d\d:\d\d:\d\d) ", doc.text[:pos])
    return {**point, "source_id": doc.source_id, "document_id": doc.id, "speaker_id": "yuzheng",
            "published_at": doc.published_at, "url": doc.source_url.split("&t=")[0],
            "timecode": times[-1] if times else "", "sha256": hashlib.sha256(path.read_bytes()).hexdigest()}


def claims(root):
    routes = json.loads((root / "context/claim-routes.json").read_text())
    seen, results = set(), []
    for route in routes["topics"]:
        if route["id"] in seen or not route["points"] or not route["match"] or not all(
                group and all(isinstance(term, str) and term.strip() for term in group) for group in route["match"]):
            raise ValueError("Invalid claim route")
        seen.add(route["id"])
        points = sorted((bind(root, p) for p in route["points"]), key=lambda p: p["published_at"])
        results.append({**route, "points": points})
    return results


def sync(root, write=False):
    for key, build in (("works", works), ("claims", claims)):
        target = root / f"catalog/{key}.json"
        value = {"schema_version": 1, key: build(root)}
        text = json.dumps(value, ensure_ascii=False, indent=2) + "\n"
        if write:
            target.write_text(text, encoding="utf-8")
        elif not target.exists() or target.read_text() != text:
            raise ValueError(f"Stale {key} catalogue, run validate_release.py --write-manifest")
