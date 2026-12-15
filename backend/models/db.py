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
