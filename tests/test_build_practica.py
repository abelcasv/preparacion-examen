from __future__ import annotations

import json
import re
import sys
import unittest
from pathlib import Path
from urllib.parse import unquote

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))

import build_practica as builder  # noqa: E402


class PracticeBankTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.data = builder.load_bank()
        cls.html = builder.build_html(cls.data)
        cls.questions = {question["id"]: question for question in cls.data["questions"]}

    def test_exact_bank_sizes_and_unique_ids(self):
        self.assertEqual(len(self.data["questions"]), 74)
        self.assertEqual(len(self.data["globalIds"]), 16)
        ids = [question["id"] for question in self.data["questions"]]
        self.assertEqual(len(ids), len(set(ids)))
        self.assertEqual(set(self.data["globalIds"]), set(self.data["globalIds"]) & set(ids))
        self.assertEqual(len(self.data["globalIds"]), len(set(self.data["globalIds"])))

    def test_each_question_has_four_options_and_one_valid_key(self):
        for question in self.data["questions"]:
            with self.subTest(question=question["id"]):
                options = question["options"]
                self.assertEqual([option["id"] for option in options], list("abcd"))
                self.assertIn(question["correctOptionId"], list("abcd"))
                self.assertEqual(len(question["stem"]), len(question["stem"].strip()))
                self.assertTrue(question["topic"])
                self.assertTrue(question["origin"])

    def test_four_explanations_and_correct_identity_match_key(self):
        source = builder.SOLUTIONS_PATH.read_text(encoding="utf-8")
        solution_map = builder.parse_solutions(source)
        for question in self.data["questions"]:
            with self.subTest(question=question["id"]):
                key = question["correctOptionId"]
                self.assertEqual(set(solution_map[question["id"]]["explanations"]), set("abcd"))
                self.assertEqual(solution_map[question["id"]]["key"], key)
                self.assertTrue(solution_map[question["id"]]["explanations"][key])
                self.assertEqual(
                    [option["id"] for option in question["options"] if option["id"] == key],
                    [key],
                )

    def test_global_questions_are_exact_original_subset(self):
        main_text = builder.QUESTIONS_PATH.read_text(encoding="utf-8")
        global_text = builder.GLOBAL_PATH.read_text(encoding="utf-8")
        self.assertEqual(builder.parse_global_ids(global_text, self.data["questions"]), self.data["globalIds"])
        global_blocks = builder._blocks(global_text, builder.GLOBAL_HEADER, "global")
        for question_id, _, _ in global_blocks:
            with self.subTest(question=question_id):
                self.assertIn(question_id, self.questions)
                self.assertEqual(self.questions[question_id]["id"], question_id)
        self.assertIn("### Q01", main_text)

    def test_shuffling_preserves_correct_answer_and_explanation_identity(self):
        for question in self.data["questions"]:
            correct_id = question["correctOptionId"]
            original = {option["id"]: option for option in question["options"]}
            # Any permutation remains correct when judged by the stable source ID.
            permutation = list(reversed(question["options"]))
            selected = next(option for option in permutation if option["id"] == correct_id)
            self.assertEqual(selected["id"], correct_id)
            self.assertEqual(selected["explanation"], original[correct_id]["explanation"])
            self.assertEqual(sum(option["id"] == correct_id for option in permutation), 1)

        app_script = self.html.split('<script id="practice-data"', 1)[1]
        self.assertIn("selectedId===q.correctOptionId", app_script)
        self.assertIn("options:shuffle(q.options.map(option=>({...option}))).map", app_script)
        self.assertIn("option.id===q.correctOptionId", app_script)
        self.assertIn("selectedId===q.correctOptionId", app_script)
        self.assertIn("function shuffle(items)", app_script)

    def test_javascript_dom_references_exist_in_template(self):
        template = builder.TEMPLATE_PATH.read_text(encoding="utf-8")
        element_ids = re.findall(r'\bid="([^"]+)"', template)
        self.assertEqual(len(element_ids), len(set(element_ids)), "IDs HTML duplicados")
        referenced_ids = set(re.findall(r'\$\("([^"]+)"\)', template))
        referenced_ids.add("practice-data")  # getElementById used by the data loader
        self.assertEqual(referenced_ids - set(element_ids), set(), "Referencia DOM sin elemento HTML")

    def test_all_questions_and_explanations_survive_html_generation(self):
        match = re.search(
            r'<script id="practice-data" type="application/json">(.*?)</script>',
            self.html,
            flags=re.DOTALL,
        )
        self.assertIsNotNone(match)
        embedded = json.loads(match.group(1))
        self.assertEqual(len(embedded["questions"]), 74)
        self.assertEqual(len(embedded["globalIds"]), 16)
        for question in embedded["questions"]:
            with self.subTest(question=question["id"]):
                self.assertTrue(question["stem"])
                self.assertEqual(len(question["options"]), 4)
                for option in question["options"]:
                    self.assertTrue(option["text"])
                    self.assertTrue(option["explanation"])
        self.assertNotIn("<script src=", self.html.lower())
        self.assertNotRegex(self.html, r"\bfetch\s*\(")

    def test_html_json_escapes_script_termination(self):
        sample = dict(self.data)
        sample["questions"] = [
            {
                "id": 999,
                "stem": "</script><img src=x onerror=alert(1)>",
                "options": [],
            }
        ]
        generated = builder.build_html(sample)
        self.assertNotIn("</script><img", generated)
        self.assertIn(r"\u003c/script\u003e", generated)

    def test_generated_file_is_current(self):
        self.assertTrue(builder.OUTPUT_PATH.exists())
        current = builder.OUTPUT_PATH.read_text(encoding="utf-8")
        self.assertEqual(current, self.html)

    def test_all_markdown_local_links_resolve(self):
        problems = []
        for markdown in ROOT.rglob("*.md"):
            text = markdown.read_text(encoding="utf-8")
            for target in re.findall(r"\[[^]]+\]\(([^)]+)\)", text):
                if target.startswith(("http://", "https://", "#", "mailto:")):
                    continue
                relative = unquote(target.split("#", 1)[0])
                if relative and not (markdown.parent / relative).exists():
                    problems.append((markdown.relative_to(ROOT), target))
        self.assertEqual(problems, [])


if __name__ == "__main__":
    unittest.main()
