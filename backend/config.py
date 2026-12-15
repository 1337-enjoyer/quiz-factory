"""Настройки приложения, читаемые из переменных окружения (.env).

Вынесено отдельно, чтобы роуты и точка входа не зависели друг от друга
напрямую (иначе возник бы циклический импорт).
"""

import os

from dotenv import load_dotenv

import models

load_dotenv()

# Разрешённый источник для CORS.
CORS_ORIGIN = os.getenv("CORS_ORIGIN", "http://localhost:5173")

# Режим администратора: включает эндпоинт генерации викторин.
ADMIN_MODE = os.getenv("ADMIN_MODE", "false").strip().lower() == "true"

# Единственный пользователь приложения (без аутентификации).
USER_ID = models.DEFAULT_USER_ID
