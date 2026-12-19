#!/usr/bin/env python3
"""Build the offline practice app from the authoritative Markdown question bank."""

from __future__ import annotations

import argparse
import hashlib
import json
import re
import sys
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
QUESTIONS_PATH = ROOT / "parcial-2" / "preguntas" / "preguntas-por-tema.md"
GLOBAL_PATH = ROOT / "parcial-2" / "preguntas" / "preguntas-globales.md"
SOLUTIONS_PATH = ROOT / "parcial-2" / "preguntas" / "soluciones-razonadas.md"
OFFICIAL_DIR = ROOT / "parcial-2" / "analisis-examen-oficial"
OFFICIAL_TRANSCRIPTION_PATH = OFFICIAL_DIR / "01-transcripcion-examen.md"
OFFICIAL_SOLUTIONS_PATH = OFFICIAL_DIR / "02-solucionario-razonado.md"
TEMPLATE_PATH = Path(__file__).with_name("practica_template.html")
OUTPUT_PATH = ROOT / "parcial-2" / "practica" / "index.html"

QUESTION_HEADER = re.compile(r"^### Q(\d+) — (.+)$", re.MULTILINE)
GLOBAL_HEADER = re.compile(r"^## Q(\d+) — (.+)$", re.MULTILINE)
SOLUTION_HEADER = re.compile(r"^### Q(\d+) — ([a-d])$", re.MULTILINE)
OPTION_LINE = re.compile(r"^([a-d])\)\s+(.*?)\s*$")
SOLUTION_LINE = re.compile(r"^- ([a-d])\) (Correcta|Incorrecta):\s*(.+?)\s*$")
ORIGIN_LINE = re.compile(r"^\*\*Origen:\*\*\s*(.+?)\s*$", re.MULTILINE)
KEY_LINE = re.compile(r"^\*\*Clave:\*\*\s*([a-d])\.", re.MULTILINE)

OFFICIAL_COLLECTION_ID = "parcial2-oficial"
OFFICIAL_COLLECTION_LABEL = "Examen oficial del curso anterior"
OFFICIAL_EXCLUDED_IDS = frozenset({"P07", "P11", "P15", "P21", "P33", "P41", "P42"})
OFFICIAL_HEADER = re.compile(r"^## (P\d{2})\s*$", re.MULTILINE)
OFFICIAL_PAGE_LINE = re.compile(r"^\*\*Página:\*\*\s*(.+?)\s*$", re.MULTILINE)
OFFICIAL_TRANSCRIPTION_OPT = re.compile(r"^([a-d])\.\s*(.+?)\s*$")
OFFICIAL_SOL_PAGE_LINE = re.compile(r"^- \*\*Página en examen:\*\*\s*(.+?)\s*$", re.MULTILINE)
OFFICIAL_SOL_STATE_LINE = re.compile(
    r"^- \*\*Estado de verificación:\*\*\s*`(VERIFICADA|VERIFICADA_CON_OBSERVACION|REQUIERE_REVISION)`\s*$",
    re.MULTILINE,
)
OFFICIAL_SOL_KEY_LINE = re.compile(
    r"^- \*\*Respuesta propuesta:\*\*\s*((?:`[a-d]`(?:\s*,\s*)?)+)",
    re.MULTILINE,
)
OFFICIAL_SOL_REF_LINE = re.compile(r"^- \*\*Referencia en `Apuntes Tema 3\.pdf`:\*\*\s*(.+?)\s*$", re.MULTILINE)
OFFICIAL_SOL_OPT_LINE = re.compile(r"^- ([a-d])\)\s*\*\*([^*]+?)\*\*\s*(.+?)\s*$")
OFFICIAL_SOL_OBS_LINE = re.compile(
    r"^\*\*Ambigüedades, erratas o supuestos no especificados:\*\*\s*(.+?)\s*$",
    re.MULTILINE,
)

OFFICIAL_CHAPTER_LABELS = {
    6: "Cap. 6 — Introducción y transformaciones",
    7: "Cap. 7 — Multiplicadores de Lagrange y KKT",
    8: "Cap. 8 — Programación Lineal y Regresión L1",
    9: "Cap. 9 — Programación Entera",
    10: "Cap. 10 — Penalización y Punto Interior",
}

OFFICIAL_PRE_NOTICES = {
    "P02": (
        "Errata tipográfica en el PDF original: «z2» representa z² y «ez» "
        "representa e^z (superíndices omitidos en el examen impreso)."
    ),
    "P03": (
        "Errata tipográfica en el PDF original: «f(x, y) = x2 + y2» representa "
        "f(x, y) = x² + y² (superíndices omitidos en el examen impreso)."
    ),
    "P10": (
        "Nota de notación: el examen denota la restricción por g; en "
        "Apuntes Tema 3.pdf (Cap. 7) las igualdades se escriben como "
        "h(x) = 0 y g se reserva para desigualdades."
    ),
    "P14": (
        "Convención 1/ρ de los apuntes: en Apuntes Tema 3.pdf (Cap. 10, ec. 10.5 y "
        "Algoritmo 29, p. 214) el término de barrera es (1/ρ)·p_barrier(x), por lo que "
        "al disminuir ρ aumenta 1/ρ y la barrera domina el objetivo (al aumentar ρ "
        "disminuye 1/ρ). No confundir con parametrizaciones externas del tipo "
        "μ·p_barrier(x) con μ → 0⁺."
    ),
    "P19": (
        "Pregunta de respuesta múltiple: hay más de una alternativa correcta según los "
        "apuntes (Simplex y Punto Interior resuelven programación lineal). Debes marcar "
        "exactamente todas las correctas."
    ),
    "P22": (
        "Aviso sobre hipótesis: la forma de igualdad del Simplex (ec. 8.3, p. 164) "
        "minimiza con igualdades Ax = b, pero presupone linealidad, x ≥ 0, b ≥ 0 y "
        "disponer de una base factible inicial; si falta, puede ser necesario introducir "
        "variables artificiales y usar Fase I (Sec. 8.4.4, p. 171)."
    ),
    "P27": (
        "Errata tipográfica en el PDF original: «sin2(z)» representa sin²(z) "
        "y «e(-z)» representa e^(-z) (superíndices omitidos en el examen impreso)."
    ),
    "P48": (
        "Nota sobre fuentes: los apuntes citan expresamente planificación de la producción "
        "y logística/transporte (Cap. 9); la gestión de inventario es una aplicación "
        "adicional clásica modelable con variables enteras/binarias y costes fijos."
    ),
    "P50": (
        "Advertencia estadística: que L1 y L2 den resultados similares sin valores "
        "atípicos no es un teorema matemático general; depende de las características "
        "de los datos y del modelo de ruido (p. ej., ruido simétrico donde media y "
        "mediana condicionadas coinciden, p. 186)."
    ),
}

TOPICS = (
    "3.1 Introducción",
    "3.2 Multiplicadores de Lagrange",
    "3.3 Programación lineal",
    "3.4 Método Simplex",
    "Miniproyecto de regresión robusta",
    "3.5 Programación entera y modelado",
    "3.6 Penalización y dualidad",
    "3.7 Métodos de punto interior",
    "Integración",
)


class BankError(ValueError):
    """Raised when source Markdown is incomplete or internally inconsistent."""


def _blocks(text: str, pattern: re.Pattern[str], source_name: str) -> list[tuple[int, str, str]]:
    headers = list(pattern.finditer(text))
    result: list[tuple[int, str, str]] = []
    seen: set[int] = set()
    for index, match in enumerate(headers):
        question_id = int(match.group(1))
        if question_id in seen:
            raise BankError(f"{source_name}: identificador Q{question_id:02} duplicado")
        seen.add(question_id)
        end = headers[index + 1].start() if index + 1 < len(headers) else len(text)
        result.append((question_id, match.group(2).strip(), text[match.start():end]))
    return result


def parse_solutions(text: str) -> dict[int, dict]:
    parsed: dict[int, dict] = {}
    headers = list(SOLUTION_HEADER.finditer(text))
    for index, match in enumerate(headers):
        question_id = int(match.group(1))
        if question_id in parsed:
            raise BankError(f"soluciones: Q{question_id:02} duplicada")
        key = match.group(2)
        end = headers[index + 1].start() if index + 1 < len(headers) else len(text)
        block = text[match.start():end]
        explanations: dict[str, str] = {}
        correctness: dict[str, str] = {}
        for line in block.splitlines():
            item = SOLUTION_LINE.match(line)
            if not item:
                continue
            letter, status, explanation = item.groups()
            if letter in explanations:
                raise BankError(f"soluciones Q{question_id:02}: alternativa {letter} repetida")
            explanations[letter] = explanation.strip()
            correctness[letter] = status
        if set(explanations) != set("abcd"):
            raise BankError(
                f"soluciones Q{question_id:02}: se esperaban cuatro explicaciones, "
                f"se encontraron {sorted(explanations)}"
            )
        marked_correct = [letter for letter, status in correctness.items() if status == "Correcta"]
        if marked_correct != [key]:
            raise BankError(
                f"soluciones Q{question_id:02}: marca Correcta {marked_correct}, clave {key}"
            )
        parsed[question_id] = {"key": key, "explanations": explanations}
    return parsed


def topic_for(question_id: int, origin: str) -> str:
    if question_id == 46:
        return "Integración"
    pages = [int(value) for value in re.findall(r"\d+", origin)]
    if not pages:
        raise BankError(f"Q{question_id:02}: no se pudo leer la página de origen {origin!r}")
    page = pages[0]
    if page in (148, 149):
        return "3.2 Multiplicadores de Lagrange"
    if 4 <= page <= 11:
        return TOPICS[0]
    if 13 <= page <= 21:
        return TOPICS[1]
    if 23 <= page <= 40:
        return TOPICS[2]
    if 42 <= page <= 61:
        return TOPICS[3]
    if 63 <= page <= 79:
        return TOPICS[4]
    if 81 <= page <= 115 or 159 <= page <= 175:
        return TOPICS[5]
    if 117 <= page <= 135:
        return TOPICS[6]
    if 137 <= page <= 150:
        return TOPICS[7]
    raise BankError(f"Q{question_id:02}: origen fuera de los temas reconocidos: {origin}")


def parse_questions(text: str, solutions: dict[int, dict]) -> list[dict]:
    parsed: list[dict] = []
    for question_id, title, block in _blocks(text, QUESTION_HEADER, "banco"):
        origin_matches = ORIGIN_LINE.findall(block)
        key_matches = KEY_LINE.findall(block)
        if len(origin_matches) != 1 or len(key_matches) != 1:
            raise BankError(f"Q{question_id:02}: falta o se repite origen/clave")
        origin = origin_matches[0].strip()
        key = key_matches[0]
        option_matches = []
        for line in block.splitlines():
            option = OPTION_LINE.match(line)
            if option:
                option_matches.append((option.group(1), option.group(2).strip()))
        if len(option_matches) != 4 or {letter for letter, _ in option_matches} != set("abcd"):
            raise BankError(f"Q{question_id:02}: se requieren exactamente las opciones a), b), c), d)")
        if question_id not in solutions:
            raise BankError(f"Q{question_id:02}: no hay solución razonada")
        solution = solutions[question_id]
        if solution["key"] != key:
            raise BankError(
                f"Q{question_id:02}: clave del banco {key} y clave de soluciones {solution['key']}"
            )
        option_map = dict(option_matches)
        options = []
        for letter in "abcd":
            explanation = solution["explanations"][letter]
            if not explanation:
                raise BankError(f"Q{question_id:02}: explicación vacía para {letter}")
            options.append(
                {
                    "id": letter,
                    "text": option_map[letter],
                    "explanation": explanation,
                }
            )
        origin_start = ORIGIN_LINE.search(block)
        assert origin_start is not None
        option_positions = [m.start() for m in re.finditer(r"^[a-d]\)\s+", block, re.MULTILINE)]
        if len(option_positions) != 4:
            raise BankError(f"Q{question_id:02}: no se pudo delimitar el enunciado")
        stem = block[origin_start.end():option_positions[0]].strip()
        stem = re.sub(r"\s+", " ", stem)
        if not stem:
            raise BankError(f"Q{question_id:02}: enunciado vacío")
        parsed.append(
            {
                "id": question_id,
                "uid": f"tema3:Q{question_id:02}",
                "collectionId": "tema3",
                "code": f"Q{question_id:02}",
                "title": title,
                "topic": topic_for(question_id, origin),
                "origin": origin,
                "stem": stem,
                "options": options,
                "correctOptionId": key,
            }
        )
    if set(solutions) != {question["id"] for question in parsed}:
        missing = sorted(set(solutions) - {question["id"] for question in parsed})
        raise BankError(f"Soluciones sin pregunta correspondiente: {missing}")
    return parsed


def parse_global_ids(text: str, questions: list[dict]) -> list[int]:
    headers = list(GLOBAL_HEADER.finditer(text))
    ids = [int(match.group(1)) for match in headers]
    if len(ids) != 16:
        raise BankError(f"Banco global: se esperaban 16 preguntas, se encontraron {len(ids)}")
    if len(ids) != len(set(ids)):
        raise BankError("Banco global: hay identificadores repetidos")
    by_id = {question["id"]: question for question in questions}
    for index, match in enumerate(headers):
        question_id = int(match.group(1))
        if question_id not in by_id:
            raise BankError(f"Banco global: Q{question_id:02} no existe en el banco por tema")
        end = headers[index + 1].start() if index + 1 < len(headers) else len(text)
        block = text[match.start():end]
        origin = ORIGIN_LINE.search(block)
        key = KEY_LINE.search(block)
        if not origin or not key or origin.group(1).strip() != by_id[question_id]["origin"]:
            raise BankError(f"Banco global: origen inconsistente en Q{question_id:02}")
        option_map = {
            option.group(1): option.group(2).strip()
            for line in block.splitlines()
            if (option := OPTION_LINE.match(line))
        }
        if option_map != {option["id"]: option["text"] for option in by_id[question_id]["options"]}:
            raise BankError(f"Banco global: alternativas distintas de la original en Q{question_id:02}")
        if key.group(1) != by_id[question_id]["correctOptionId"]:
            raise BankError(f"Banco global: clave distinta de la original en Q{question_id:02}")
    return ids


def _official_blocks(text: str, source_name: str) -> dict[str, str]:
    headers = list(OFFICIAL_HEADER.finditer(text))
    result: dict[str, str] = {}
    for index, match in enumerate(headers):
        qid = match.group(1)
        if qid in result:
            raise BankError(f"{source_name}: identificador {qid} duplicado")
        end = headers[index + 1].start() if index + 1 < len(headers) else len(text)
        result[qid] = text[match.start():end]
    return result


def official_topic_for(qid: str, reference: str) -> str:
    chapters = [int(value) for value in re.findall(r"Capítulo (\d+)", reference)]
    if not chapters:
        raise BankError(f"Examen oficial {qid}: no se pudo determinar el capítulo en {reference!r}")
    primary = chapters[0]
    if primary == 6 and 9 in chapters:
        primary = 9
    elif primary == 6 and 10 in chapters and ("Cuadro 6.1" in reference or "Sección 10.3" in reference):
        primary = 10
    elif 9 in chapters and primary != 9:
        primary = 9
    if primary not in OFFICIAL_CHAPTER_LABELS:
        raise BankError(f"Examen oficial {qid}: capítulo inesperado {primary} en {reference!r}")
    return OFFICIAL_CHAPTER_LABELS[primary]


def _extract_official_stem_and_options(qid: str, block: str) -> tuple[str, str, dict[str, str]]:
    page_match = OFFICIAL_PAGE_LINE.search(block)
    if not page_match:
        raise BankError(f"Examen oficial {qid}: falta la línea **Página:** en transcripción")
    page = page_match.group(1).strip()
    lines = block[page_match.end():].splitlines()
    stem_lines: list[str] = []
    options: list[tuple[str, str]] = []
    for line in lines:
        stripped = line.strip()
        if stripped.startswith("**Observaciones de transcripción:**") or stripped == "---":
            break
        opt_match = OFFICIAL_TRANSCRIPTION_OPT.match(line)
        if opt_match:
            options.append((opt_match.group(1), opt_match.group(2).strip()))
        elif not options:
            stem_lines.append(line)
    if len(options) != 4 or [letter for letter, _ in options] != list("abcd"):
        raise BankError(f"Examen oficial {qid}: se requieren exactamente las opciones a.–d. en transcripción")
    stem = re.sub(r"\s+", " ", " ".join(stem_lines)).strip()
    if not stem:
        raise BankError(f"Examen oficial {qid}: enunciado vacío en transcripción")
    return page, stem, dict(options)


def parse_official_exam(transcription_text: str, solutions_text: str) -> dict:
    trans_blocks = _official_blocks(transcription_text, "transcripción oficial")
    sol_blocks = _official_blocks(solutions_text, "solucionario oficial")
    expected_ids = [f"P{i:02d}" for i in range(1, 54)]
    if list(trans_blocks) != expected_ids:
        raise BankError(f"Transcripción oficial: se esperaban P01–P53, se encontraron {len(trans_blocks)}")
    if list(sol_blocks) != expected_ids:
        raise BankError(f"Solucionario oficial: se esperaban P01–P53, se encontraron {len(sol_blocks)}")

    parsed_trans: dict[str, tuple[str, str, dict[str, str]]] = {}
    for qid in expected_ids:
        parsed_trans[qid] = _extract_official_stem_and_options(qid, trans_blocks[qid])

    if parsed_trans["P07"][1] != parsed_trans["P06"][1] or parsed_trans["P07"][2] != parsed_trans["P06"][2]:
        raise BankError("Examen oficial: P07 debe conservarse como duplicado literal de P06")
    if "[truncada en el original]" not in trans_blocks["P21"]:
        raise BankError("Examen oficial: P21 debe conservar la anotación [truncada en el original]")

    revision_ids: set[str] = set()
    included_questions: list[dict] = []
    status_counts = {"VERIFICADA": 0, "VERIFICADA_CON_OBSERVACION": 0}

    for qid in expected_ids:
        s_block = sol_blocks[qid]
        page_match = OFFICIAL_SOL_PAGE_LINE.search(s_block)
        state_match = OFFICIAL_SOL_STATE_LINE.search(s_block)
        ref_match = OFFICIAL_SOL_REF_LINE.search(s_block)
        obs_match = OFFICIAL_SOL_OBS_LINE.search(s_block)
        if not (page_match and state_match and ref_match and obs_match):
            raise BankError(f"Solucionario oficial {qid}: faltan campos obligatorios")

        t_page, stem, option_texts = parsed_trans[qid]
        s_page = page_match.group(1).strip()
        if t_page != s_page:
            raise BankError(f"Examen oficial {qid}: página distinta ({t_page!r} vs {s_page!r})")

        state = state_match.group(1)
        if state == "REQUIERE_REVISION":
            revision_ids.add(qid)
            if qid not in OFFICIAL_EXCLUDED_IDS:
                raise BankError(f"Examen oficial {qid}: REQUIERE_REVISION debe estar excluida")
            continue

        if qid in OFFICIAL_EXCLUDED_IDS:
            continue

        key_match = OFFICIAL_SOL_KEY_LINE.search(s_block)
        if not key_match:
            raise BankError(f"Solucionario oficial {qid}: falta respuesta propuesta")
        keys = re.findall(r"`([a-d])`", key_match.group(1))
        if not keys or len(keys) != len(set(keys)):
            raise BankError(f"Solucionario oficial {qid}: clave inválida {key_match.group(1)!r}")
        is_multiple = len(keys) > 1
        if is_multiple and qid != "P19":
            raise BankError(f"Solucionario oficial {qid}: solo P19 admite respuesta múltiple")

        opt_explanations: dict[str, str] = {}
        marked_correct: list[str] = []
        for line in s_block.splitlines():
            item = OFFICIAL_SOL_OPT_LINE.match(line)
            if not item:
                continue
            letter, raw_label, body = item.groups()
            if letter in opt_explanations:
                raise BankError(f"Solucionario oficial {qid}: alternativa {letter} repetida")
            label_clean = raw_label.strip().rstrip(":")
            if label_clean.startswith("Correcta"):
                marked_correct.append(letter)
            if label_clean in ("Correcta", "Incorrecta"):
                opt_explanations[letter] = body.strip()
            elif label_clean.startswith("Correcta ("):
                note = label_clean[len("Correcta "):].strip()
                opt_explanations[letter] = f"{note} — {body.strip()}"
            elif label_clean.startswith("Incorrecta ("):
                note = label_clean[len("Incorrecta "):].strip()
                opt_explanations[letter] = f"{note} — {body.strip()}"
            else:
                opt_explanations[letter] = f"{label_clean} — {body.strip()}"

        if set(opt_explanations) != set("abcd"):
            raise BankError(f"Solucionario oficial {qid}: faltan explicaciones de opciones")
        if sorted(marked_correct) != sorted(keys):
            raise BankError(
                f"Solucionario oficial {qid}: marca Correcta {marked_correct}, clave {keys}"
            )

        raw_obs = obs_match.group(1).strip()
        if state == "VERIFICADA_CON_OBSERVACION":
            if not raw_obs or raw_obs.startswith("Ninguna"):
                raise BankError(f"Solucionario oficial {qid}: VERIFICADA_CON_OBSERVACION sin observación")
            observation = raw_obs
        else:
            observation = "" if raw_obs.startswith("Ninguna") else raw_obs

        options = [
            {
                "id": letter,
                "text": option_texts[letter],
                "explanation": opt_explanations[letter],
            }
            for letter in "abcd"
        ]
        status_counts[state] += 1
        uid = f"{OFFICIAL_COLLECTION_ID}:{qid}"
        included_questions.append(
            {
                "id": uid,
                "uid": uid,
                "collectionId": OFFICIAL_COLLECTION_ID,
                "originalId": qid,
                "code": qid,
                "title": f"Examen oficial ({t_page})",
                "topic": official_topic_for(qid, ref_match.group(1).strip()),
                "origin": f"Parcial_2oh.pdf · {t_page}",
                "page": t_page,
                "reference": ref_match.group(1).strip(),
                "verificationStatus": state,
                "observation": observation,
                "preNotice": OFFICIAL_PRE_NOTICES.get(qid, ""),
                "stem": stem,
                "options": options,
                "multipleChoice": is_multiple,
                "correctOptionId": keys[0] if not is_multiple else None,
                "correctOptionIds": sorted(keys),
            }
        )

    if revision_ids != {"P11", "P15", "P33", "P41", "P42"}:
        raise BankError(f"Examen oficial: conjunto REQUIERE_REVISION inesperado: {sorted(revision_ids)}")
    if len(included_questions) != 46:
        raise BankError(f"Examen oficial: se esperaban 46 preguntas, se encontraron {len(included_questions)}")
    if status_counts != {"VERIFICADA": 26, "VERIFICADA_CON_OBSERVACION": 20}:
        raise BankError(f"Examen oficial: conteo de estados inesperado: {status_counts}")

    return {
        "id": OFFICIAL_COLLECTION_ID,
        "label": OFFICIAL_COLLECTION_LABEL,
        "source": "Parcial_2oh.pdf",
        "referenceSource": "Apuntes Tema 3.pdf",
        "totalInDocument": len(expected_ids),
        "excludedIds": sorted(OFFICIAL_EXCLUDED_IDS),
        "count": len(included_questions),
        "statusCounts": status_counts,
        "questions": included_questions,
    }


def load_bank() -> dict:
    try:
        question_text = QUESTIONS_PATH.read_text(encoding="utf-8")
        global_text = GLOBAL_PATH.read_text(encoding="utf-8")
        solution_text = SOLUTIONS_PATH.read_text(encoding="utf-8")
        official_trans_text = OFFICIAL_TRANSCRIPTION_PATH.read_text(encoding="utf-8")
        official_sol_text = OFFICIAL_SOLUTIONS_PATH.read_text(encoding="utf-8")
    except OSError as exc:
        raise BankError(f"No se pudo leer un Markdown fuente: {exc}") from exc

    solutions = parse_solutions(solution_text)
    questions = parse_questions(question_text, solutions)
    if len(questions) != 74:
        raise BankError(f"Banco por tema: se esperaban 74 preguntas, se encontraron {len(questions)}")
    ids = [question["id"] for question in questions]
    if len(ids) != len(set(ids)):
        raise BankError("Hay identificadores duplicados en el banco por tema")
    global_ids = parse_global_ids(global_text, questions)

    official = parse_official_exam(official_trans_text, official_sol_text)
    all_uids = [q["uid"] for q in questions] + [q["uid"] for q in official["questions"]]
    if len(all_uids) != len(set(all_uids)):
        raise BankError("Hay identificadores uid duplicados entre colecciones")

    digest = hashlib.sha256(
        (
            question_text
            + "\0"
            + global_text
            + "\0"
            + solution_text
            + "\0"
            + official_trans_text
            + "\0"
            + official_sol_text
        ).encode("utf-8")
    ).hexdigest()
    return {
        "version": digest,
        "topics": list(TOPICS),
        "questions": questions,
        "globalIds": global_ids,
        "collections": [
            {
                "id": "tema3",
                "label": "Banco anterior (Tema 3)",
                "count": len(questions),
                "globalCount": len(global_ids),
            },
            official,
        ],
    }


def build_html(data: dict, template: str | None = None) -> str:
    if template is None:
        try:
            template = TEMPLATE_PATH.read_text(encoding="utf-8")
        except OSError as exc:
            raise BankError(f"No se pudo leer la plantilla: {exc}") from exc
    placeholder = "__PRACTICA_DATA_JSON__"
    if template.count(placeholder) != 1:
        raise BankError(f"La plantilla debe contener exactamente un marcador {placeholder}")
    payload = json.dumps(data, ensure_ascii=False, separators=(",", ":"))
    # Keep JSON inside an inert script element and prevent it closing that element.
    payload = (
        payload.replace("&", "\\u0026")
        .replace("<", "\\u003c")
        .replace(">", "\\u003e")
        .replace("\u2028", "\\u2028")
        .replace("\u2029", "\\u2029")
    )
    return template.replace(placeholder, payload)


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true", help="falla si index.html falta o está desactualizado")
    args = parser.parse_args(argv)
    try:
        data = load_bank()
        expected = build_html(data)
        official_count = next(
            col["count"] for col in data["collections"] if col["id"] == OFFICIAL_COLLECTION_ID
        )
        if args.check:
            if not OUTPUT_PATH.exists():
                print(f"Falta el HTML generado: {OUTPUT_PATH.relative_to(ROOT)}", file=sys.stderr)
                return 1
            current = OUTPUT_PATH.read_text(encoding="utf-8")
            if current != expected:
                print("index.html está desactualizado; ejecuta python scripts/build_practica.py", file=sys.stderr)
                return 1
            print(
                f"index.html está actualizado: {len(data['questions'])} preguntas, "
                f"{len(data['globalIds'])} globales, {official_count} del examen oficial "
                "y 4 explicaciones por pregunta."
            )
            return 0
        OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
        OUTPUT_PATH.write_text(expected, encoding="utf-8", newline="\n")
        print(
            f"Generado {OUTPUT_PATH.relative_to(ROOT)} "
            f"({len(data['questions'])} Tema 3 + {official_count} examen oficial)."
        )
        return 0
    except BankError as exc:
        print(f"Error en fuente de preguntas: {exc}", file=sys.stderr)
        return 2


if __name__ == "__main__":
    raise SystemExit(main())
