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


class OfficialExamCollectionTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.data = builder.load_bank()
        cls.html = builder.build_html(cls.data)
        cls.official = next(
            col for col in cls.data["collections"] if col["id"] == builder.OFFICIAL_COLLECTION_ID
        )
        cls.questions = {q["originalId"]: q for q in cls.official["questions"]}
        match = re.search(
            r'<script id="practice-data" type="application/json">(.*?)</script>',
            cls.html,
            flags=re.DOTALL,
        )
        assert match is not None
        cls.embedded = json.loads(match.group(1))
        cls.embedded_official = next(
            col for col in cls.embedded["collections"] if col["id"] == builder.OFFICIAL_COLLECTION_ID
        )

    def test_official_collection_counts_and_status_breakdown(self):
        self.assertEqual(self.official["totalInDocument"], 53)
        self.assertEqual(self.official["count"], 46)
        self.assertEqual(len(self.official["questions"]), 46)
        statuses = [q["verificationStatus"] for q in self.official["questions"]]
        self.assertEqual(statuses.count("VERIFICADA"), 26)
        self.assertEqual(statuses.count("VERIFICADA_CON_OBSERVACION"), 20)
        self.assertEqual(statuses.count("REQUIERE_REVISION"), 0)

    def test_excluded_questions_are_absent_from_app_and_preserved_in_sources(self):
        excluded = {"P07", "P11", "P15", "P21", "P33", "P41", "P42"}
        self.assertEqual(set(self.official["excludedIds"]), excluded)
        self.assertEqual(set(self.questions) & excluded, set())

        trans_text = builder.OFFICIAL_TRANSCRIPTION_PATH.read_text(encoding="utf-8")
        sol_text = builder.OFFICIAL_SOLUTIONS_PATH.read_text(encoding="utf-8")
        for qid in excluded:
            self.assertIn(f"## {qid}\n", trans_text)
            self.assertIn(f"## {qid}\n", sol_text)
        self.assertIn("c.Para sustituir los coeficientes de regresión por variables en", trans_text)
        self.assertIn("[truncada en el original]", trans_text)

    def test_unique_ids_and_no_cross_collection_contamination(self):
        old_uids = [q["uid"] for q in self.data["questions"]]
        new_uids = [q["uid"] for q in self.official["questions"]]
        self.assertEqual(len(old_uids), 74)
        self.assertEqual(len(new_uids), 46)
        self.assertEqual(len(set(old_uids) | set(new_uids)), 120)
        self.assertEqual(set(old_uids) & set(new_uids), set())
        self.assertTrue(all(uid.startswith("tema3:Q") for uid in old_uids))
        self.assertTrue(all(uid.startswith("parcial2-oficial:P") for uid in new_uids))
        self.assertEqual(len(self.data["globalIds"]), 16)
        self.assertEqual(len(self.data["topics"]), 9)
        for q in self.data["questions"]:
            self.assertNotEqual(q.get("collectionId"), builder.OFFICIAL_COLLECTION_ID)

    def test_official_questions_traceability_and_shuffling_identity(self):
        for q in self.official["questions"]:
            with self.subTest(question=q["originalId"]):
                self.assertTrue(q["uid"])
                self.assertEqual(q["id"], q["uid"])
                self.assertTrue(q["page"])
                self.assertTrue(q["origin"].startswith("Parcial_2oh.pdf"))
                self.assertTrue(q["reference"])
                self.assertIn(q["verificationStatus"], ("VERIFICADA", "VERIFICADA_CON_OBSERVACION"))
                self.assertEqual([opt["id"] for opt in q["options"]], list("abcd"))
                original = {opt["id"]: opt for opt in q["options"]}
                permutation = list(reversed(q["options"]))
                self.assertIsInstance(q["multipleChoice"], bool)
                self.assertTrue(q["correctOptionIds"])
                if q["multipleChoice"]:
                    self.assertEqual(q["originalId"], "P19")
                    self.assertIsNone(q["correctOptionId"])
                    self.assertEqual(q["correctOptionIds"], ["b", "d"])
                else:
                    self.assertIn(q["correctOptionId"], list("abcd"))
                    self.assertEqual(q["correctOptionIds"], [q["correctOptionId"]])
                for key_id in q["correctOptionIds"]:
                    matched = [opt for opt in permutation if opt["id"] == key_id]
                    self.assertEqual(len(matched), 1)
                    self.assertEqual(matched[0]["explanation"], original[key_id]["explanation"])
                for opt in q["options"]:
                    self.assertTrue(opt["text"])
                    self.assertTrue(opt["explanation"])

    def test_observed_questions_warnings_and_p14_rho_notice_persist(self):
        observed = [
            q for q in self.embedded_official["questions"]
            if q["verificationStatus"] == "VERIFICADA_CON_OBSERVACION"
        ]
        self.assertEqual(len(observed), 20)
        for q in observed:
            with self.subTest(question=q["originalId"]):
                self.assertTrue(q["observation"])

        by_orig = {q["originalId"]: q for q in self.embedded_official["questions"]}
        multi_ids = [q["originalId"] for q in self.embedded_official["questions"] if q.get("multipleChoice")]
        self.assertEqual(multi_ids, ["P19"])
        for q in self.embedded["questions"]:
            self.assertFalse(q.get("multipleChoice", False))

        p12 = by_orig["P12"]
        self.assertFalse(p12["multipleChoice"])
        self.assertEqual(p12["correctOptionId"], "d")
        self.assertEqual(p12["correctOptionIds"], ["d"])
        self.assertIn("costes reducidos", p12["options"][3]["explanation"].lower())

        p14 = by_orig["P14"]
        self.assertEqual(p14["verificationStatus"], "VERIFICADA_CON_OBSERVACION")
        self.assertFalse(p14["multipleChoice"])
        self.assertEqual(p14["correctOptionId"], "a")
        self.assertEqual(p14["correctOptionIds"], ["a"])
        self.assertIn("1/ρ", p14["preNotice"])
        self.assertIn("al disminuir ρ aumenta 1/ρ", p14["preNotice"])
        self.assertNotIn("\\frac", p14["preNotice"])
        self.assertIn("1/\\rho", p14["observation"])
        self.assertIn("1/\\rho", p14["options"][0]["explanation"])

        p19 = by_orig["P19"]
        self.assertTrue(p19["multipleChoice"])
        self.assertIsNone(p19["correctOptionId"])
        self.assertEqual(p19["correctOptionIds"], ["b", "d"])
        self.assertEqual(p19["options"][1]["text"], "Método Simplex.")
        self.assertEqual(p19["options"][3]["text"], "Método de Punto Interior.")
        self.assertTrue(p19["preNotice"])
        self.assertNotIn("\\", p19["preNotice"])

        p22 = by_orig["P22"]
        self.assertFalse(p22["multipleChoice"])
        self.assertEqual(p22["correctOptionId"], "b")
        self.assertIn("base factible inicial", p22["preNotice"])
        self.assertNotIn("\\", p22["preNotice"])

        p48 = by_orig["P48"]
        self.assertEqual(p48["verificationStatus"], "VERIFICADA")
        self.assertFalse(p48["multipleChoice"])
        self.assertEqual(p48["correctOptionId"], "d")
        self.assertIn("inventario", p48["preNotice"].lower())
        self.assertNotIn("\\", p48["preNotice"])

        p50 = by_orig["P50"]
        self.assertFalse(p50["multipleChoice"])
        self.assertEqual(p50["correctOptionId"], "d")
        self.assertIn("teorema", p50["preNotice"].lower())
        self.assertIn("ruido", p50["preNotice"].lower())
        self.assertNotIn("\\", p50["preNotice"])

        for qid in ("P02", "P03", "P10", "P14", "P19", "P22", "P27", "P48", "P50"):
            self.assertTrue(by_orig[qid]["preNotice"], f"Falta preNotice en {qid}")
            self.assertNotIn("\\", by_orig[qid]["preNotice"])

        for q in self.embedded_official["questions"]:
            self.assertNotIn(q["originalId"], q["title"])
            for opt in q["options"]:
                self.assertFalse(opt["explanation"].startswith("Correcta ("))
                self.assertFalse(opt["explanation"].startswith("Incorrecta ("))

    def test_html_integration_and_legacy_storage_compatibility(self):
        self.assertEqual(len(self.embedded["questions"]), 74)
        self.assertEqual(len(self.embedded["globalIds"]), 16)
        self.assertEqual(len(self.embedded_official["questions"]), 46)
        self.assertIn('<option value="official">Examen oficial del curso anterior · 46 preguntas</option>', self.html)
        self.assertIn('id="question-warning"', self.html)
        self.assertIn('id="multi-actions"', self.html)
        self.assertIn('id="confirm-multi-button"', self.html)
        app_script = self.html.split('<script id="practice-data"', 1)[1]
        self.assertIn('const STORAGE_KEY="oh-practica-v1"', app_script)
        self.assertIn("function normalizeSavedStats(raw)", app_script)
        self.assertIn("function questionKey(q)", app_script)
        self.assertIn("function isCorrectOption(q,option)", app_script)
        self.assertIn("function isAnswerCorrect(q,selectedId)", app_script)
        self.assertIn("function confirmMultiAnswer()", app_script)
        self.assertIn('if(source==="official")return officialCollection.questions.slice()', app_script)
        self.assertIn("try{", app_script)
        self.assertIn(".review-item summary{list-style:none;cursor:pointer;padding:14px 16px;display:grid;grid-template-columns:28px minmax(0,1fr) auto auto;", self.html)
        self.assertIn('.review-item summary{grid-template-columns:24px minmax(0,1fr) auto;align-items:start}', self.html)
        self.assertIn('if(name==="config"){document.title="Práctica de test — Optimización y Heurística";renderStats()}', app_script)
        self.assertNotIn("<script src=", self.html.lower())
        self.assertNotRegex(self.html, r"\bfetch\s*\(")


if __name__ == "__main__":
    unittest.main()
