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
    DEFAULT_WEIGHT,
    DIFFICULTY_WEIGHTS,
    MAX_LEVEL,
    MIN_LEVEL,
    WEIGHT_MAX,
    WEIGHT_MIN,
    WEIGHT_STEP,
    clamp_weight,
    difficulty_to_weight,
    get_connection,
    init_db,
    weight_to_difficulty,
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
    get_weight_log,
    save_result,
    update_quiz_weight,
)

__all__ = [
    "DB_PATH",
    "DEFAULT_LEVEL",
    "DEFAULT_USER_ID",
    "DEFAULT_WEIGHT",
    "DIFFICULTY_WEIGHTS",
    "MAX_LEVEL",
    "MIN_LEVEL",
    "WEIGHT_MAX",
    "WEIGHT_MIN",
    "WEIGHT_STEP",
    "clamp_weight",
    "difficulty_to_weight",
    "get_connection",
    "init_db",
    "weight_to_difficulty",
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
    "get_weight_log",
    "save_result",
    "update_quiz_weight",
]
