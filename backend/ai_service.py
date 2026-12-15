"""Генерация вопросов викторин.

Основной источник — DeepSeek (OpenAI-совместимый API через proxyapi.ru).
Если токен не задан или запрос к AI не удался, используется fallback —
OpenTDB (https://opentdb.com). Модуль не зависит от FastAPI.
"""

import html
import json
import os
import random
import re

import httpx
from dotenv import load_dotenv

from models.db import (
    WEIGHT_MAX,
    WEIGHT_MIN,
    clamp_weight,
    difficulty_to_weight,
)

load_dotenv()

API_TOKEN = os.getenv("API_TOKEN", "").strip()
BASE_URL = os.getenv("BASE_URL", "https://proxyapi.ru/").strip()
AI_MODEL = os.getenv("AI_MODEL", "deepseek-v4-flash").strip()
AI_TIMEOUT = float(os.getenv("AI_TIMEOUT", "60"))
AI_TEMPERATURE = float(os.getenv("AI_TEMPERATURE", "0.7"))
OPENTDB_URL = os.getenv(
    "OPENTDB_URL", "https://opentdb.com/api.php"
).strip()

DIFFICULTIES = ("easy", "medium", "hard")
DEFAULT_DIFFICULTY = "medium"


def normalize_difficulty(difficulty: str | None) -> str:
    """Приводит сложность к одному из допустимых значений."""
    value = (difficulty or "").strip().lower()
    return value if value in DIFFICULTIES else DEFAULT_DIFFICULTY


def generate_quiz(
    topic: str,
    difficulty: str,
    count: int,
    title: str | None = None,
) -> dict:
    """Генерирует викторину и возвращает её описание.

    Возвращаемый словарь:
    ``{"topic", "difficulty", "title", "source", "questions"}``,
    где ``questions`` — список словарей
    ``{"question", "options", "correct", "explanation"}``.
    """
    topic = (topic or "Общие знания").strip()
    difficulty = normalize_difficulty(difficulty)
    count = max(1, min(20, int(count or 5)))
    title = (title or "").strip() or f"{topic} — {difficulty}"

    questions = _generate_with_deepseek(topic, difficulty, count)
    source = "deepseek"

    if not questions:
        questions = _generate_with_opentdb(topic, difficulty, count)
        source = "opentdb"

    return {
        "topic": topic,
        "difficulty": difficulty,
        "title": title,
        "weight": difficulty_to_weight(difficulty),
        "source": source,
        "questions": questions,
    }


# --- DeepSeek ----------------------------------------------------------------

def _chat_endpoint(base_url: str) -> str:
    """URL chat/completions для OpenAI-совместимого API."""
    return base_url.rstrip("/") + "/v1/chat/completions"


def _build_messages(topic: str, difficulty: str, count: int) -> list[dict]:
    """Формирует сообщения для чат-модели."""
    system = (
        "Ты генератор викторин. Отвечай строго валидным JSON без пояснений "
        "и без markdown-разметки."
    )
    user = (
        f"Сгенерируй викторину на тему «{topic}» сложности {difficulty}.\n"
        f"Ровно {count} вопросов. Верни JSON-массив объектов со полями:\n"
        '"question" — текст вопроса (строка),\n'
        '"options" — массив из 4 вариантов ответа (строки),\n'
        '"correct" — индекс правильного варианта (0..3),\n'
        '"explanation" — краткое пояснение правильного ответа (строка),\n'
        f'"weight" — числовой вес сложности вопроса от {WEIGHT_MIN:g} '
        f"до {WEIGHT_MAX:g} (1 — очень лёгкий, 5 — очень сложный), "
        f"согласованный с общей сложностью {difficulty}.\n"
        "Вопросы не должны повторяться."
    )
    return [
        {"role": "system", "content": system},
        {"role": "user", "content": user},
    ]


def _generate_with_deepseek(
    topic: str, difficulty: str, count: int
) -> list[dict]:
    """Запрос к DeepSeek. При любой ошибке возвращает пустой список."""
    if not API_TOKEN:
        return []

    payload = {
        "model": AI_MODEL,
        "messages": _build_messages(topic, difficulty, count),
        "temperature": AI_TEMPERATURE,
    }
    headers = {
        "Authorization": f"Bearer {API_TOKEN}",
        "Content-Type": "application/json",
    }

    try:
        response = httpx.post(
            _chat_endpoint(BASE_URL),
            json=payload,
            headers=headers,
            timeout=AI_TIMEOUT,
        )
        response.raise_for_status()
        data = response.json()
        content = data["choices"][0]["message"]["content"]
        return _parse_questions(content, count, difficulty)
    except (httpx.HTTPError, KeyError, ValueError, TypeError):
        return []


def _parse_questions(text: str, count: int, difficulty: str) -> list[dict]:
    """Извлекает JSON-массив вопросов из ответа модели."""
    if not text:
        return []

    cleaned = text.strip()
    # Убираем markdown-обёртку ```json ... ```
    cleaned = re.sub(r"^```(?:json)?", "", cleaned).strip()
    cleaned = re.sub(r"```$", "", cleaned).strip()

    # Берём фрагмент от первой '[' до последней ']'.
    start = cleaned.find("[")
    end = cleaned.rfind("]")
    if start == -1 or end == -1 or end < start:
        return []

    try:
        raw = json.loads(cleaned[start:end + 1])
    except json.JSONDecodeError:
        return []

    if not isinstance(raw, list):
        return []

    return _normalize_questions(raw, count, difficulty)


def _normalize_questions(
    raw: list, count: int, difficulty: str
) -> list[dict]:
    """Валидирует и нормализует список вопросов."""
    fallback_weight = difficulty_to_weight(difficulty)
    result: list[dict] = []
    for item in raw:
        if not isinstance(item, dict):
            continue
        question = str(item.get("question", "")).strip()
        options = item.get("options")
        if not question or not isinstance(options, list):
            continue
        options = [str(opt).strip() for opt in options if str(opt).strip()]
        if len(options) < 2:
            continue
        try:
            correct = int(item.get("correct", 0))
        except (TypeError, ValueError):
            correct = 0
        if correct < 0 or correct >= len(options):
            correct = 0
        try:
            weight = clamp_weight(
                float(item.get("weight", fallback_weight))
            )
        except (TypeError, ValueError):
            weight = fallback_weight
        result.append(
            {
                "question": question,
                "options": options,
                "correct": correct,
                "explanation": str(item.get("explanation", "")).strip(),
                "weight": weight,
            }
        )
        if len(result) >= count:
            break
    return result


# --- OpenTDB (fallback) ------------------------------------------------------

def _generate_with_opentdb(
    topic: str, difficulty: str, count: int
) -> list[dict]:
    """Резервная генерация через OpenTDB. Ошибки гасятся в пустой список."""
    params: dict[str, str | int] = {"amount": count, "type": "multiple"}
    if difficulty in DIFFICULTIES:
        params["difficulty"] = difficulty

    try:
        response = httpx.get(
            OPENTDB_URL, params=params, timeout=AI_TIMEOUT
        )
        response.raise_for_status()
        data = response.json()
    except (httpx.HTTPError, ValueError):
        return []

    results = data.get("results")
    if not isinstance(results, list):
        return []

    questions: list[dict] = []
    for item in results:
        question = html.unescape(str(item.get("question", ""))).strip()
        correct_answer = html.unescape(
            str(item.get("correct_answer", ""))
        ).strip()
        incorrect = [
            html.unescape(str(a)).strip()
            for a in item.get("incorrect_answers", [])
        ]
        if not question or not correct_answer or not incorrect:
            continue

        options = [correct_answer, *incorrect]
        random.shuffle(options)
        correct = options.index(correct_answer)

        item_difficulty = str(item.get("difficulty", "")).strip().lower()
        weight = difficulty_to_weight(item_difficulty or difficulty)

        questions.append(
            {
                "question": question,
                "options": options,
                "correct": correct,
                "explanation": f"Правильный ответ: {correct_answer}",
                "weight": weight,
            }
        )
        if len(questions) >= count:
            break

    return questions
