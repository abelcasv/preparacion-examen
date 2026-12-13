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
TEMPLATE_PATH = Path(__file__).with_name("practica_template.html")
OUTPUT_PATH = ROOT / "parcial-2" / "practica" / "index.html"

QUESTION_HEADER = re.compile(r"^### Q(\d+) — (.+)$", re.MULTILINE)
GLOBAL_HEADER = re.compile(r"^## Q(\d+) — (.+)$", re.MULTILINE)
SOLUTION_HEADER = re.compile(r"^### Q(\d+) — ([a-d])$", re.MULTILINE)
OPTION_LINE = re.compile(r"^([a-d])\)\s+(.*?)\s*$")
SOLUTION_LINE = re.compile(r"^- ([a-d])\) (Correcta|Incorrecta):\s*(.+?)\s*$")
ORIGIN_LINE = re.compile(r"^\*\*Origen:\*\*\s*(.+?)\s*$", re.MULTILINE)
KEY_LINE = re.compile(r"^\*\*Clave:\*\*\s*([a-d])\.", re.MULTILINE)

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


def load_bank() -> dict:
    try:
        question_text = QUESTIONS_PATH.read_text(encoding="utf-8")
        global_text = GLOBAL_PATH.read_text(encoding="utf-8")
        solution_text = SOLUTIONS_PATH.read_text(encoding="utf-8")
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
    digest = hashlib.sha256(
        (question_text + "\0" + global_text + "\0" + solution_text).encode("utf-8")
    ).hexdigest()
    return {
        "version": digest,
        "topics": list(TOPICS),
        "questions": questions,
        "globalIds": global_ids,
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
        expected = build_html(load_bank())
        if args.check:
            if not OUTPUT_PATH.exists():
                print(f"Falta el HTML generado: {OUTPUT_PATH.relative_to(ROOT)}", file=sys.stderr)
                return 1
            current = OUTPUT_PATH.read_text(encoding="utf-8")
            if current != expected:
                print("index.html está desactualizado; ejecuta python scripts/build_practica.py", file=sys.stderr)
                return 1
            print("index.html está actualizado: 74 preguntas, 16 globales y 4 explicaciones por pregunta.")
            return 0
        OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
        OUTPUT_PATH.write_text(expected, encoding="utf-8", newline="\n")
        print(f"Generado {OUTPUT_PATH.relative_to(ROOT)} ({len(load_bank()['questions'])} preguntas).")
        return 0
    except BankError as exc:
        print(f"Error en fuente de preguntas: {exc}", file=sys.stderr)
        return 2


if __name__ == "__main__":
    raise SystemExit(main())
