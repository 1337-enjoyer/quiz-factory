"""Слой доступа к данным Quiz Factory.

Пакет собран из подмодулей: базовое подключение и схема (``db``), работа с
уровнем пользователя (``level``) и викторинами (``quizzes``). Публичные имена
реэкспортируются здесь, поэтому прежний импорт ``import models`` продолжает
работать без изменений.
"""

from .db import (
    DB_PATH,
    DEFAULT_LEVEL,
    DEFAULT_USER_ID,
    MAX_LEVEL,
    MIN_LEVEL,
    get_connection,
    init_db,
)
from .level import (
    get_adaptation_log,
    get_level,
    level_to_difficulty,
    log_adaptation,
    reset,
    set_level,
)
from .quizzes import (
    create_quiz,
    get_quiz,
    get_questions,
    get_quizzes,
    save_result,
)

__all__ = [
    "DB_PATH",
    "DEFAULT_LEVEL",
    "DEFAULT_USER_ID",
    "MAX_LEVEL",
    "MIN_LEVEL",
    "get_connection",
    "init_db",
    "get_adaptation_log",
    "get_level",
    "level_to_difficulty",
    "log_adaptation",
    "reset",
    "set_level",
    "create_quiz",
    "get_quiz",
    "get_questions",
    "get_quizzes",
    "save_result",
]
