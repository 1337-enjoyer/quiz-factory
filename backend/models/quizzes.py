"""Работа с викторинами, вопросами и результатами прохождения."""

import json

from .db import (
    _now,
    clamp_weight,
    difficulty_to_weight,
    get_connection,
    weight_to_difficulty,
)


def create_quiz(
    topic: str,
    difficulty: str,
    title: str,
    questions: list[dict],
    created_by: str = "admin",
    weight: float | None = None,
) -> int:
    """Создаёт викторину с вопросами и возвращает её id.

    ``questions`` — список словарей вида
    ``{"question": str, "options": list[str], "correct": int,
    "explanation": str, "weight": float}`` (поле ``weight`` опционально).

    ``weight`` — стартовый вес сложности викторины. Если не задан,
    вычисляется по метке ``difficulty`` (easy → 1, medium → 3, hard → 5).
    """
    quiz_weight = clamp_weight(
        weight if weight is not None else difficulty_to_weight(difficulty)
    )
    default_question_weight = difficulty_to_weight(difficulty)

    conn = get_connection()
    try:
        cursor = conn.execute(
            """
            INSERT INTO quizzes
                (topic, difficulty, title, weight, created_by, created_at)
            VALUES (?, ?, ?, ?, ?, ?)
            """,
            (topic, difficulty, title, quiz_weight, created_by, _now()),
        )
        quiz_id = cursor.lastrowid or 0
        for q in questions:
            try:
                question_weight = clamp_weight(
                    q.get("weight", default_question_weight)
                )
            except (TypeError, ValueError):
                question_weight = default_question_weight
            conn.execute(
                """
                INSERT INTO questions
                    (quiz_id, question, options, correct, explanation,
                     weight)
                VALUES (?, ?, ?, ?, ?, ?)
                """,
                (
                    quiz_id,
                    q["question"],
                    json.dumps(q["options"], ensure_ascii=False),
                    int(q["correct"]),
                    q.get("explanation", ""),
                    question_weight,
                ),
            )
        conn.commit()
        return quiz_id
    finally:
        conn.close()


def get_quizzes() -> list[dict]:
    """Все викторины с количеством вопросов и числом прохождений.

    ``plays`` — количество записей в ``quiz_results`` для викторины, т.е.
    мера популярности. ``COUNT(DISTINCT ...)`` защищает от дублирования
    строк из-за двух LEFT JOIN.
    """
    conn = get_connection()
    try:
        rows = conn.execute(
            """
            SELECT q.id, q.topic, q.difficulty, q.title, q.weight,
                   q.created_by, q.created_at,
                   COUNT(DISTINCT qu.id) AS question_count,
                   COUNT(DISTINCT r.id)  AS plays
            FROM quizzes q
            LEFT JOIN questions qu ON qu.quiz_id = q.id
            LEFT JOIN quiz_results r ON r.quiz_id = q.id
            GROUP BY q.id
            ORDER BY q.created_at DESC, q.id DESC
            """
        ).fetchall()
        return [dict(row) for row in rows]
    finally:
        conn.close()


def get_quiz(quiz_id: int) -> dict | None:
    """Метаданные викторины по id или ``None``."""
    conn = get_connection()
    try:
        row = conn.execute(
            "SELECT id, topic, difficulty, title, weight, created_by, "
            "created_at "
            "FROM quizzes WHERE id = ?",
            (quiz_id,),
        ).fetchone()
        return dict(row) if row else None
    finally:
        conn.close()


def get_questions(quiz_id: int, include_answers: bool = False) -> list[dict]:
    """Вопросы викторины.

    При ``include_answers=False`` правильные ответы и пояснения не отдаются
    (для клиента); при ``True`` возвращаются полностью (для проверки).
    """
    conn = get_connection()
    try:
        rows = conn.execute(
            "SELECT id, question, options, correct, explanation, weight "
            "FROM questions WHERE quiz_id = ? ORDER BY id",
            (quiz_id,),
        ).fetchall()
    finally:
        conn.close()

    result: list[dict] = []
    for row in rows:
        item = {
            "id": row["id"],
            "question": row["question"],
            "options": json.loads(row["options"]),
            "weight": row["weight"],
        }
        if include_answers:
            item["correct"] = row["correct"]
            item["explanation"] = row["explanation"]
        result.append(item)
    return result


def save_result(quiz_id: int, user_id: int, total: int, correct: int) -> int:
    """Сохраняет результат прохождения, возвращает id записи."""
    conn = get_connection()
    try:
        cursor = conn.execute(
            """
            INSERT INTO quiz_results
                (quiz_id, user_id, total, correct, created_at)
            VALUES (?, ?, ?, ?, ?)
            """,
            (quiz_id, user_id, total, correct, _now()),
        )
        conn.commit()
        return cursor.lastrowid or 0
    finally:
        conn.close()


def update_quiz_weight(
    quiz_id: int, new_weight: float, reason: str
) -> tuple[float, float] | None:
    """Меняет вес сложности викторины и пишет запись в журнал весов.

    Возвращает ``(old_weight, new_weight)`` или ``None``, если викторины
    нет. Метка ``difficulty`` синхронизируется с новым весом, чтобы
    каталог отображал актуальную сложность.
    """
    conn = get_connection()
    try:
        row = conn.execute(
            "SELECT weight FROM quizzes WHERE id = ?", (quiz_id,)
        ).fetchone()
        if row is None:
            return None
        old_weight = float(row["weight"])
        clamped = clamp_weight(new_weight)
        conn.execute(
            "UPDATE quizzes SET weight = ?, difficulty = ? WHERE id = ?",
            (clamped, weight_to_difficulty(clamped), quiz_id),
        )
        conn.execute(
            """
            INSERT INTO quiz_weight_log
                (quiz_id, old_weight, new_weight, reason, created_at)
            VALUES (?, ?, ?, ?, ?)
            """,
            (quiz_id, old_weight, clamped, reason, _now()),
        )
        conn.commit()
        return old_weight, clamped
    finally:
        conn.close()


def get_weight_log(quiz_id: int, limit: int = 5) -> list[dict]:
    """Последние ``limit`` изменений веса викторины (сначала новые)."""
    conn = get_connection()
    try:
        rows = conn.execute(
            """
            SELECT id, quiz_id, old_weight, new_weight, reason, created_at
            FROM quiz_weight_log
            WHERE quiz_id = ?
            ORDER BY id DESC
            LIMIT ?
            """,
            (quiz_id, limit),
        ).fetchall()
        return [dict(row) for row in rows]
    finally:
        conn.close()
