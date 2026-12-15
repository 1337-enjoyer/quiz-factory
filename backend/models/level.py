"""Работа с уровнем пользователя и журналом адаптации."""

from .db import (
    DEFAULT_LEVEL,
    DEFAULT_USER_ID,
    MAX_LEVEL,
    MIN_LEVEL,
    _now,
    get_connection,
)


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
