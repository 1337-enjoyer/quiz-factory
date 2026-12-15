"""Слой доступа к данным Quiz Factory.

Используется стандартный модуль ``sqlite3`` без ORM. Все таблицы создаются
автоматически при старте приложения. Работает единственный пользователь
``user_id = 1`` (без аутентификации).
"""

import json
import os
import sqlite3
from datetime import datetime, timezone
from pathlib import Path

from dotenv import load_dotenv

# Загружаем переменные окружения из backend/.env (если файл есть).
load_dotenv()

# --- Константы ---------------------------------------------------------------

# Единственный пользователь приложения.
DEFAULT_USER_ID = 1

# Стартовый и границы уровня.
DEFAULT_LEVEL = 3
MIN_LEVEL = 1
MAX_LEVEL = 5

# Абсолютный путь к БД: относительный DB_PATH считается от папки backend/.
_BASE_DIR = Path(__file__).resolve().parent
_db_path_env = os.getenv("DB_PATH", "quiz.db")
if os.path.isabs(_db_path_env):
    DB_PATH = _db_path_env
else:
    DB_PATH = str(_BASE_DIR / _db_path_env)


# --- Служебные функции -------------------------------------------------------

def _now() -> str:
    """Текущее время в ISO 8601 (UTC)."""
    return datetime.now(timezone.utc).isoformat()


def get_connection() -> sqlite3.Connection:
    """Новое соединение с БД (по одному на вызов — безопасно в потоках)."""
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    conn.execute("PRAGMA foreign_keys = ON")
    return conn


def init_db() -> None:
    """Создаёт таблицы и гарантирует наличие записи уровня пользователя."""
    conn = get_connection()
    try:
        conn.executescript(
            """
            CREATE TABLE IF NOT EXISTS quizzes (
                id          INTEGER PRIMARY KEY AUTOINCREMENT,
                topic       TEXT    NOT NULL,
                difficulty  TEXT    NOT NULL,
                title       TEXT    NOT NULL,
                created_by  TEXT    NOT NULL DEFAULT 'admin',
                created_at  TEXT    NOT NULL
            );

            CREATE TABLE IF NOT EXISTS questions (
                id          INTEGER PRIMARY KEY AUTOINCREMENT,
                quiz_id     INTEGER NOT NULL,
                question    TEXT    NOT NULL,
                options     TEXT    NOT NULL,   -- JSON-массив вариантов
                correct     INTEGER NOT NULL,   -- индекс правильного варианта
                explanation TEXT,
                FOREIGN KEY (quiz_id) REFERENCES quizzes (id) ON DELETE CASCADE
            );

            CREATE TABLE IF NOT EXISTS quiz_results (
                id         INTEGER PRIMARY KEY AUTOINCREMENT,
                quiz_id    INTEGER NOT NULL,
                user_id    INTEGER NOT NULL,
                total      INTEGER NOT NULL,
                correct    INTEGER NOT NULL,
                created_at TEXT    NOT NULL,
                FOREIGN KEY (quiz_id) REFERENCES quizzes (id) ON DELETE CASCADE
            );

            CREATE TABLE IF NOT EXISTS user_level (
                user_id    INTEGER PRIMARY KEY,
                level      INTEGER NOT NULL,
                updated_at TEXT    NOT NULL
            );

            CREATE TABLE IF NOT EXISTS adaptation_log (
                id         INTEGER PRIMARY KEY AUTOINCREMENT,
                user_id    INTEGER NOT NULL,
                quiz_id    INTEGER,
                old_level  INTEGER NOT NULL,
                new_level  INTEGER NOT NULL,
                reason     TEXT    NOT NULL,
                created_at TEXT    NOT NULL
            );
            """
        )
        conn.execute(
            "INSERT OR IGNORE INTO user_level (user_id, level, updated_at) "
            "VALUES (?, ?, ?)",
            (DEFAULT_USER_ID, DEFAULT_LEVEL, _now()),
        )
        conn.commit()
    finally:
        conn.close()


# --- Уровень пользователя ----------------------------------------------------

def get_level(user_id: int = DEFAULT_USER_ID) -> int:
    """Возвращает текущий уровень пользователя (по умолчанию 3)."""
    conn = get_connection()
    try:
        row = conn.execute(
            "SELECT level FROM user_level WHERE user_id = ?", (user_id,)
        ).fetchone()
        return row["level"] if row else DEFAULT_LEVEL
    finally:
        conn.close()


def set_level(user_id: int, level: int) -> None:
    """Устанавливает уровень пользователя с ограничением 1..5."""
    level = max(MIN_LEVEL, min(MAX_LEVEL, int(level)))
    conn = get_connection()
    try:
        conn.execute(
            """
            INSERT INTO user_level (user_id, level, updated_at)
            VALUES (?, ?, ?)
            ON CONFLICT(user_id) DO UPDATE SET
                level = excluded.level,
                updated_at = excluded.updated_at
            """,
            (user_id, level, _now()),
        )
        conn.commit()
    finally:
        conn.close()


def level_to_difficulty(level: int) -> str:
    """Сопоставляет уровень пользователя и сложность викторины."""
    if level <= 2:
        return "easy"
    if level == 3:
        return "medium"
    return "hard"


def log_adaptation(
    user_id: int,
    quiz_id: int | None,
    old_level: int,
    new_level: int,
    reason: str,
) -> None:
    """Пишет запись в журнал адаптации."""
    conn = get_connection()
    try:
        conn.execute(
            """
            INSERT INTO adaptation_log
                (user_id, quiz_id, old_level, new_level, reason, created_at)
            VALUES (?, ?, ?, ?, ?, ?)
            """,
            (user_id, quiz_id, old_level, new_level, reason, _now()),
        )
        conn.commit()
    finally:
        conn.close()


def get_adaptation_log(
    user_id: int = DEFAULT_USER_ID, limit: int = 5
) -> list[dict]:
    """Последние ``limit`` записей журнала адаптации (сначала новые)."""
    conn = get_connection()
    try:
        rows = conn.execute(
            """
            SELECT id, user_id, quiz_id, old_level, new_level,
                   reason, created_at
            FROM adaptation_log
            WHERE user_id = ?
            ORDER BY id DESC
            LIMIT ?
            """,
            (user_id, limit),
        ).fetchall()
        return [dict(row) for row in rows]
    finally:
        conn.close()


def reset(user_id: int = DEFAULT_USER_ID) -> int:
    """Сбрасывает уровень к 3 и очищает журнал адаптации."""
    conn = get_connection()
    try:
        conn.execute(
            "DELETE FROM adaptation_log WHERE user_id = ?", (user_id,)
        )
        conn.execute(
            "INSERT INTO user_level (user_id, level, updated_at) "
            "VALUES (?, ?, ?) "
            "ON CONFLICT(user_id) DO UPDATE SET "
            "level = excluded.level, updated_at = excluded.updated_at",
            (user_id, DEFAULT_LEVEL, _now()),
        )
        conn.commit()
        return DEFAULT_LEVEL
    finally:
        conn.close()


# --- Викторины и вопросы -----------------------------------------------------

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
