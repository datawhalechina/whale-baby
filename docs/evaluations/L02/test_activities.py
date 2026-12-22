"""从仓库根目录执行 python3 -B docs/evaluations/L02/test_activities.py。只用标准库。"""
import json
import re
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[3]
SKILL = ROOT / ".agents/skills/whale-baby-activities"
REFERENCES = SKILL / "references"
ENTRY = SKILL / "SKILL.md"
QUESTIONS = ROOT / "docs/evaluations/L02/questions.md"


class ActivitiesTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.entry_text = ENTRY.read_text(encoding="utf-8")
        cls.questions_text = QUESTIONS.read_text(encoding="utf-8")

    def test_skill_frontmatter_and_reference_links(self):
        frontmatter = re.match(r"\A---\n(.*?)\n---\n", self.entry_text, re.S)
        self.assertIsNotNone(frontmatter)
        metadata = frontmatter.group(1)
        self.assertRegex(metadata, r"(?m)^name: whale-baby-activities$")
        self.assertRegex(metadata, r"(?m)^description: \".+\"$")
        self.assertRegex(metadata, r'(?m)^  version: "[0-9]+\.[0-9]+\.[0-9]+"$')
        self.assertRegex(metadata, r'(?m)^  code: "L02"$')

        links = re.findall(r"\]\((references/[^)#]+\.md)\)", self.entry_text)
        reference_files = {f"references/{path.name}" for path in REFERENCES.glob("*.md")}
        self.assertEqual(set(links), reference_files)
        self.assertEqual(len(links), len(reference_files))
        for link in links:
            self.assertTrue((SKILL / link).is_file(), link)

    def test_knowledge_cards_have_traceable_metadata(self):
        cards = []
        for path in sorted(REFERENCES.glob("*.md")):
            text = path.read_text(encoding="utf-8")
            sections = re.split(r"(?m)^## ", text)[1:]
            self.assertTrue(sections, path.name)
            cards.extend((path, section) for section in sections)

        self.assertEqual(len(cards), 9)
        ids = []
        required_fields = (
            r"\*\*适用条件\*\*：",
            r"\*\*答案\*\*：",
            r"\*\*ID\*\*[：:]",
            r"\*\*类型\*\*[：:]",
            r"\*\*出处\*\*[：:]",
            r"\*\*提供者 / 确认人\*\*[：:]",
            r"\*\*核对时间 / 有效期\*\*[：:]",
            r"\*\*能否公开\*\*[：:]",
        )
        for path, section in cards:
            for field in required_fields:
                self.assertRegex(section, field, path.name)
            cond = re.search(r"\*\*适用条件\*\*：(.+)", section)
            ans = re.search(r"\*\*答案\*\*：(.+)", section)
            self.assertIsNotNone(cond, path.name)
            self.assertIsNotNone(ans, path.name)
            self.assertLessEqual(
                len(cond.group(1)) + len(ans.group(1)),
                200,
                f"{path.name}: 适用条件与答案合计超过 200 字",
            )
            card_id = re.search(r"\*\*ID\*\*[：:]\s*(\S+)", section)
            self.assertIsNotNone(card_id, path.name)
            ids.append(card_id.group(1))
            self.assertTrue(card_id.group(1).startswith("L02-"))
            self.assertRegex(section, r"https?://\S+", path.name)
            self.assertRegex(section, r"\d{4}-\d{2}-\d{2}", path.name)
        self.assertEqual(len(ids), len(set(ids)))
        self.assertEqual(
            set(ids), {
                "L02-TYPE-001", "L02-TYPE-002", "L02-JOIN-001", "L02-JOIN-002",
                "L02-MATCH-001", "L02-FIELD-001",
                "L02-OTHER-001", "L02-OTHER-002", "L02-CAL-001",
            }
        )

    def test_question_set_has_six_unique_questions_and_rubrics(self):
        question_table = self.questions_text.split("## 评审要点", 1)[0]
        question_ids = re.findall(r"(?m)^\| (L02-0[1-6]) \| .+ \|$", question_table)
        self.assertEqual(question_ids, [f"L02-0{number}" for number in range(1, 7)])
        self.assertEqual(len(set(question_ids)), 6)
        rubric_start = self.questions_text.index("## 评审要点")
        rubric_end = self.questions_text.index("## 补充边界抽查")
        rubric = self.questions_text[rubric_start:rubric_end]
        for question_id in question_ids:
            self.assertIn(f"| {question_id} |", rubric)
        self.assertIn("6 题均预期触发 **L02 · `whale-baby-activities`**", rubric)
        self.assertIn("正式答复需给出结论、可执行的下一步和带核对时间的出处", rubric)

    def test_activity_rules_cover_dynamic_and_boundary_cases(self):
        required_urls = (
            "https://teamlearning.datawhale.cn/activities",
            "https://teamlearning.datawhale.cn/wishes",
            "https://www.datawhale.cn/activity",
        )
        for url in required_urls:
            self.assertIn(url, self.entry_text)
        required_rules = (
            "报名中",
            "求再开一期",
            "已截止",
            "已结束",
            "仅显示已开始",
            "待确认",
            "不能据此声称没有活动或已实时核验",
        )
        for rule in required_rules:
            self.assertIn(rule, self.entry_text)
        self.assertTrue("已满" in self.entry_text or "已满员" in self.entry_text)
        self.assertIn("所有组队学习场次报名成功后", (REFERENCES / "participation-guide.md").read_text(encoding="utf-8"))
        matching = (REFERENCES / "activity-matching.md").read_text(encoding="utf-8")
        self.assertIn("页面未说明时标「未说明」", matching)
        self.assertIn("不能默认免费", matching)
        self.assertIn("L02-MATCH-001", matching)
        self.assertIn("L02-FIELD-001", matching)
        field_card = matching.split("L02-FIELD-001", 1)[1]
        self.assertRegex(field_card, r"\*\*类型\*\*：稳定")
        self.assertRegex(field_card, r"\*\*核对时间 / 有效期\*\*：\d{4}-\d{2}-\d{2}\s*/\s*不适用")

        other = (REFERENCES / "other-activities.md").read_text(encoding="utf-8")
        for activity_type in ("高校行", "大咖讲座", "实践学习", "经典共读"):
            self.assertIn(activity_type, other)
        self.assertIn("不要套用组队学习", other)

        calendar = (REFERENCES / "activity-calendar.md").read_text(encoding="utf-8")
        self.assertIn("不提供固定的静态年度日历", calendar)
        self.assertIn("L02-CAL-001", calendar)

        self.assertIn("L02-05", self.questions_text)
        self.assertIn("必须实时核对当期公开页面", self.questions_text)

    def test_web_snapshot_and_evaluation_assets_are_explicit(self):
        snapshot = ROOT / "docs/evaluations/L02/records/2026-12-18-web-check.md"
        self.assertTrue(snapshot.is_file())
        snapshot_text = snapshot.read_text(encoding="utf-8")
        for marker in (
            "开始学",
            "我想学",
            "官网活动页",
            "2026-12-18",
            "没有开放报名的活动",
            "已满员",
            "状态冲突",
        ):
            self.assertIn(marker, snapshot_text)

        matrix = ROOT / "docs/evaluations/L02/records/exception-matrix.md"
        self.assertTrue(matrix.is_file())
        matrix_text = matrix.read_text(encoding="utf-8")
        for marker in ("网页空白", "需要登录", "筛选无结果", "已截止", "已结束", "待确认"):
            self.assertIn(marker, matrix_text)

        record_template = ROOT / "docs/evaluations/L02/records/dual-platform-records.json"
        self.assertTrue(record_template.is_file())
        record_data = json.loads(record_template.read_text(encoding="utf-8"))
        self.assertEqual(record_data.get("recordShape", {}).get("status"), "待测")

        scorer_text = (ROOT / "docs/evaluations/L02/records/score_activities.py").read_text(encoding="utf-8")
        for key in ("unconfirmedTriggers", "crossSkillMisTriggerRate", "rulesPassRate", "citationPassRate"):
            self.assertIn(key, scorer_text)


if __name__ == "__main__":
    unittest.main()
