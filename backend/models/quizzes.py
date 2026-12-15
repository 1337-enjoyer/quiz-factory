"""Работа с викторинами, вопросами и результатами прохождения."""

import json

from .db import _now, get_connection


def create_quiz(
    topic: str,
    difficulty: str,
    title: str,
    questions: list[dict],
    created_by: str = "admin",
) -> int:
    """Создаёт викторину с вопросами и возвращает её id.

    ``questions`` — список словарей вида
    ``{"question": str, "options": list[str], "correct": int,
    "explanation": str}``.
    """
    conn = get_connection()
    try:
        cursor = conn.execute(
            """
            INSERT INTO quizzes
                (topic, difficulty, title, created_by, created_at)
            VALUES (?, ?, ?, ?, ?)
            """,
            (topic, difficulty, title, created_by, _now()),
        )
        quiz_id = cursor.lastrowid or 0
        for q in questions:
            conn.execute(
                """
                INSERT INTO questions
                    (quiz_id, question, options, correct, explanation)
                VALUES (?, ?, ?, ?, ?)
                """,
                (
                    quiz_id,
                    q["question"],
                    json.dumps(q["options"], ensure_ascii=False),
                    int(q["correct"]),
                    q.get("explanation", ""),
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
            SELECT q.id, q.topic, q.difficulty, q.title, q.created_by,
                   q.created_at,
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
            "SELECT id, topic, difficulty, title, created_by, created_at "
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
            "SELECT id, question, options, correct, explanation "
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
