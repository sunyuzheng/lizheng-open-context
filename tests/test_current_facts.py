import copy
import json
from pathlib import Path
import shutil
import tempfile
import sys
import unittest

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
import current_facts as facts
import search


class CurrentFactTests(unittest.TestCase):
    def test_released_values_are_raw_indexable_quotes_at_the_matching_url(self):
        rows = json.loads(facts.outputs(ROOT)[facts.FACTS_PATH])["facts"]
        for fact in rows:
            ref = fact["source"]
            docs = search.parse_markdown(ROOT/ref["path"])
            self.assertTrue(any(doc.source_url == ref["url"] and ref["quote"] in doc.text for doc in docs), fact["id"])
        facts.sync(ROOT)

    def test_the_free_community_entry_carries_the_address_the_page_links_to(self):
        # The answer service matches a question to a subject's facts by kind. Under "access" this line made
        # 「怎么加入 Stay Superlinear」 a fact the catalogue should hold about Stay and does not, and the reader
        # was told the first-party material was insufficient (measured 2026-12-04). Its own kind avoids that.
        rows = {row["id"]: row for row in json.loads(facts.outputs(ROOT)[facts.FACTS_PATH])["facts"]}
        entry = rows["free-community-entry"]
        self.assertEqual(entry["facet"], "entry")
        self.assertEqual([row["id"] for row in rows.values() if row["facet"] == "entry"], ["free-community-entry"])
        policy = json.loads((ROOT / "config/course-pages-policy.json").read_text(encoding="utf-8"))
        page = next(page for page in policy["pages"] if entry["source"]["path"].endswith(page["key"] + ".md"))
        self.assertTrue(any(f"（{target}）" in entry["value"] for target in page["link_targets"]))
        # A bare 加入 or 社区 would answer 加入课代表社区有什么好处 or 怎么加入付费社区 with this one line.
        self.assertFalse({"加入", "注册", "在哪", "链接", "地址"} & set(entry["match_terms"]))
        self.assertNotIn("社区", entry["aliases"])
        # 社区 on its own is his community only where nothing claims it: the answer service decides where that is.
        # Questions call it 你们社区 or superlinear 社区 as often as by its names (measured 2026-12-05).
        self.assertEqual(entry["standalone_names"], ["社区", "社群"])
        self.assertTrue({"你们社区", "这个社区", "superlinear ai"} <= set(entry["aliases"]))
        # 超线性学院 names the whole school, courses included: as a name of this fact it answered
        # 「超线性学院的课程怎么加入」 with the free community's line alone (measured 2026-12-04).
        self.assertNotIn("超线性学院", entry["aliases"])
        self.assertIn("超线性学院社区", entry["aliases"])

    def test_product_value_tracks_owner_window_not_earlier_update(self):
        source = "## 更新记录\n课程需要90小时。\n## 学习投入\n课程需要12小时。实践为主。"
        fetch = lambda text: facts.course_value(text, "学习投入", "课程需要", "sentence")
        self.assertEqual(fetch(source), "课程需要12小时。")
        self.assertEqual(fetch(source.replace("12小时", "8小时")), "课程需要8小时。")
        for bad in (source.replace("学习投入", "已下架"), source+"\n## 学习投入\n课程需要10小时。"):
            with self.assertRaises(ValueError):
                fetch(bad)

    def test_changing_only_public_sales_copy_cannot_override_the_course_owner(self):
        with tempfile.TemporaryDirectory() as folder:
            root = Path(folder)
            for name in ("current-fact-routes", "course-pages-policy", "course-fact-owner", "public-career-snapshot"):
                (root/"config").mkdir(exist_ok=True)
                shutil.copy(ROOT/f"config/{name}.json", root/"config")
            shutil.copytree(ROOT/"corpus/course-pages", root/"corpus/course-pages")
            page = root/"corpus/course-pages/ai-builders-2027.md"
            page.write_text(page.read_text().replace("建议总投入约40小时", "建议总投入约95小时"))
            with self.assertRaisesRegex(ValueError,"builders-effort: published wording differs"):
                facts.outputs(root)

    def test_profile_owner_updates_one_relationship_without_importing_personal_fields(self):
        sample = {"career":[{"organization":"Example","role":"Scientist","stability":"durable","private_note":"not public"}],
                  "identity":{"private_note":"not public"}}
        route = {"Example":{"id":"a","facet":"career","subject":"立正","aliases":["立正"],"match_terms":["Example"]}}
        project = lambda: facts.project_profile(json.dumps(sample).encode(), "a"*40, "2026-11-10")
        pin = project()
        self.assertNotIn("private_note", str(pin))
        rows,_ = facts.profile_outputs(pin,route)
        self.assertEqual(rows[0]["scope"],"record")
        sample["career"][0].update(role="Founder", stability="current")
        new,_ = facts.profile_outputs(project(),route)
        self.assertEqual(new[0]["scope"],"current")
        self.assertIn("Founder",new[0]["value"])
        stray = copy.deepcopy(pin)
        stray["career"][0]["private_note"] = "drop me"
        with self.assertRaises(ValueError):
            facts.profile_outputs(stray, route)
