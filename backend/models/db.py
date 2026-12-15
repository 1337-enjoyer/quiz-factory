"""Базовый слой доступа к данным Quiz Factory.

Используется стандартный модуль ``sqlite3`` без ORM. Здесь живут константы
уровня, подключение к БД и создание схемы.
"""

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

# --- Весы сложности ----------------------------------------------------------

# Числовой вес, соответствующий меткам сложности easy/medium/hard.
DIFFICULTY_WEIGHTS = {"easy": 1.0, "medium": 3.0, "hard": 5.0}

# Границы веса и шаг его изменения при адаптации после прохождения.
WEIGHT_MIN = 1.0
WEIGHT_MAX = 5.0
WEIGHT_STEP = 0.5
DEFAULT_WEIGHT = DIFFICULTY_WEIGHTS["medium"]

# Пороги перевода числового веса обратно в метку сложности.
_EASY_MAX_WEIGHT = 2.5
_MEDIUM_MAX_WEIGHT = 4.0

# Абсолютный путь к БД: относительный DB_PATH считается от папки backend/.
_BASE_DIR = Path(__file__).resolve().parent.parent
_db_path_env = os.getenv("DB_PATH", "quiz.db")
if os.path.isabs(_db_path_env):
    DB_PATH = _db_path_env
else:
    DB_PATH = str(_BASE_DIR / _db_path_env)


# --- Служебные функции -------------------------------------------------------

def _now() -> str:
    """Текущее время в ISO 8601 (UTC)."""
    return datetime.now(timezone.utc).isoformat()


def clamp_weight(weight: float) -> float:
    """Ограничивает вес сложности диапазоном [WEIGHT_MIN, WEIGHT_MAX]."""
    return max(WEIGHT_MIN, min(WEIGHT_MAX, float(weight)))


def difficulty_to_weight(difficulty: str | None) -> float:
    """Числовой вес сложности по метке easy/medium/hard.

    Неизвестная или пустая метка трактуется как ``medium``.
    """
    key = (difficulty or "").strip().lower()
    return DIFFICULTY_WEIGHTS.get(key, DEFAULT_WEIGHT)


def weight_to_difficulty(weight: float) -> str:
    """Метка сложности (easy/medium/hard) по числовому весу."""
    value = clamp_weight(weight)
    if value < _EASY_MAX_WEIGHT:
        return "easy"
    if value < _MEDIUM_MAX_WEIGHT:
        return "medium"
    return "hard"


def get_connection() -> sqlite3.Connection:
    """Новое соединение с БД (по одному на вызов — безопасно в потоках)."""
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    conn.execute("PRAGMA foreign_keys = ON")
    return conn


def _ensure_column(
    conn: sqlite3.Connection, table: str, column: str, ddl: str
) -> bool:
    """Добавляет колонку, если её нет. Возвращает ``True`` при добавлении."""
    existing = {
        row["name"] for row in conn.execute(f"PRAGMA table_info({table})")
    }
    if column in existing:
        return False
    conn.execute(f"ALTER TABLE {table} ADD COLUMN {ddl}")
    return True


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
                weight      REAL    NOT NULL DEFAULT 3.0,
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
                -- вес сложности вопроса (1..5)
                weight      REAL    NOT NULL DEFAULT 3.0,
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

            CREATE TABLE IF NOT EXISTS quiz_weight_log (
                id         INTEGER PRIMARY KEY AUTOINCREMENT,
                quiz_id    INTEGER NOT NULL,
                old_weight REAL    NOT NULL,
                new_weight REAL    NOT NULL,
                reason     TEXT    NOT NULL,
                created_at TEXT    NOT NULL,
                FOREIGN KEY (quiz_id) REFERENCES quizzes (id) ON DELETE CASCADE
            );
            """
        )

        # Миграция для баз, созданных до появления весов сложности:
        # добавляем колонку и заполняем её весом из метки difficulty.
        if _ensure_column(
            conn, "quizzes", "weight", "weight REAL NOT NULL DEFAULT 3.0"
        ):
            conn.execute(
                "UPDATE quizzes SET weight = CASE difficulty "
                "WHEN 'easy' THEN 1.0 WHEN 'hard' THEN 5.0 ELSE 3.0 END"
            )
        if _ensure_column(
            conn, "questions", "weight", "weight REAL NOT NULL DEFAULT 3.0"
        ):
            conn.execute(
                "UPDATE questions SET weight = ("
                "SELECT CASE q.difficulty "
                "WHEN 'easy' THEN 1.0 WHEN 'hard' THEN 5.0 ELSE 3.0 END "
                "FROM quizzes q WHERE q.id = questions.quiz_id)"
            )

        conn.execute(
            "INSERT OR IGNORE INTO user_level (user_id, level, updated_at) "
            "VALUES (?, ?, ?)",
            (DEFAULT_USER_ID, DEFAULT_LEVEL, _now()),
        )
        conn.commit()
    finally:
        conn.close()
