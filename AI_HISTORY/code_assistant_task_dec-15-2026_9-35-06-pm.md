**User:**

<user_message>
Напиши readme, подробно напиши про изменение весов у пользователей и квизов (как это происходит и на что это влияет). Добавь гайд на локальный запуск проекта. Гайд на загрузку базы данных из файла не нужен - бд будет в проекте уже заполненная. Если проверящий захочет протестировать механизм генерации квизов с помощью AI - то я предоставлю ключ для тестов.
</user_message>
<environment_details>
# VSCode Visible Files
AGENTS.md

# VSCode Open Tabs
frontend/src/components/QuizPlayer.jsx,backend/_smoke_test2.py,AGENTS.md

# Actively Running Terminals
## Terminal 2 (Active)
### Working Directory: `c:/Dev/quiz-factory/backend`
### Original command: `python -m uvicorn main:app --host 127.0.0.1 --port 8000`
### New Output
INFO:     127.0.0.1:52676 - "GET /api/level HTTP/1.1" 200 OK
INFO:     127.0.0.1:52677 - "GET /api/quizzes?limit=20&offset=0&sort=easy_to_hard HTTP/1.1" 200 OK
INFO:     127.0.0.1:52678 - "GET /api/level HTTP/1.1" 200 OK
INFO:     127.0.0.1:50771 - "GET /api/quizzes/4 HTTP/1.1" 200 OK
INFO:     127.0.0.1:59088 - "GET /api/quizzes/4 HTTP/1.1" 200 OK
INFO:     127.0.0.1:49362 - "POST /api/quizzes/4/submit HTTP/1.1" 200 OK
INFO:     127.0.0.1:65359 - "GET /api/level HTTP/1.1" 200 OK

## Terminal 3 (Active)
### Working Directory: `c:\Dev\quiz-factory\frontend`
### Original command: `npm run dev`

# Current Time
Current time in ISO 8601 UTC format: 2026-12-15T18:33:31.274Z
User time zone: Europe/Moscow, UTC+3:00

# Current Mode
<slug>code</slug>
<name>💻 Code</name>
<model>default</model>


# Current Workspace Directory (c:/Dev/quiz-factory) Files
AGENTS.md
README.md
backend/
backend/.env.example
backend/ai_service.py
backend/config.py
backend/main.py
backend/quiz.db
backend/requirements.txt
backend/schemas.py
backend/seed_data.json
backend/seed_data.py
backend/models/__init__.py
backend/models/db.py
backend/models/level.py
backend/models/quizzes.py
backend/routers/__init__.py
backend/routers/admin.py
backend/routers/health.py
backend/routers/level.py
backend/routers/quizzes.py
frontend/
frontend/.oxlintrc.json
frontend/index.html
frontend/package-lock.json
frontend/package.json
frontend/README.md
frontend/vite.config.js
frontend/public/favicon.svg
frontend/public/icons.svg
frontend/src/api.js
frontend/src/App.css
frontend/src/App.jsx
frontend/src/index.css
frontend/src/main.jsx
frontend/src/utils.js
frontend/src/assets/hero.png
frontend/src/assets/react.svg
frontend/src/assets/vite.svg
frontend/src/components/LevelPanel.jsx
frontend/src/components/QuizCard.jsx
frontend/src/components/QuizPlayer.jsx
frontend/src/components/QuizSortFilter.jsx
You have not created a todo list yet. Create one with `update_todo_list` if your task is complicated or involves multiple steps.
</environment_details>

---

**Assistant:**

[Reasoning]
The user wants me to write a README. Let me first check if any skill applies. The available skills are create-mcp-server and create-mode. Neither applies to writing a README. So I'll proceed with a normal response.

I need to understand the project to write a detailed README, especially about the "weights" of users and quizzes (level adaptation). Let me explore the codebase.

The AGENTS.md describes the project but the actual structure seems more elaborate (models/, routers/, config.py, schemas.py, seed_data.py). Let me read the key files to write an accurate README.

Let me read several files in parallel: backend/main.py, backend/config.py, backend/models/level.py, backend/models/quizzes.py, backend/models/db.py, backend/routers/quizzes.py, backend/routers/level.py, backend/routers/admin.py, backend/ai_service.py, backend/seed_data.py, frontend/src/api.js, README.md, requirements.txt, .env.example, package.json.

Let me start with a batch.
I'll explore the project to write an accurate README. Let me read the key files.


[Tool Use: read_file]
Path: README.md
Mode: slice
Offset: 1
Limit: 400
Indentation: {
  "anchor_line": 1,
  "max_levels": 0,
  "max_lines": 0,
  "include_siblings": false,
  "include_header": false
}
[Tool Use: read_file]
Path: backend/main.py
Mode: slice
Offset: 1
Limit: 400
Indentation: {
  "anchor_line": 1,
  "max_levels": 0,
  "max_lines": 0,
  "include_siblings": false,
  "include_header": false
}
[Tool Use: read_file]
Path: backend/config.py
Mode: slice
Offset: 1
Limit: 400
Indentation: {
  "anchor_line": 1,
  "max_levels": 0,
  "max_lines": 0,
  "include_siblings": false,
  "include_header": false
}
[Tool Use: read_file]
Path: backend/models/level.py
Mode: slice
Offset: 1
Limit: 400
Indentation: {
  "anchor_line": 1,
  "max_levels": 0,
  "max_lines": 0,
  "include_siblings": false,
  "include_header": false
}
[Tool Use: read_file]
Path: backend/models/quizzes.py
Mode: slice
Offset: 1
Limit: 400
Indentation: {
  "anchor_line": 1,
  "max_levels": 0,
  "max_lines": 0,
  "include_siblings": false,
  "include_header": false
}
[Tool Use: read_file]
Path: backend/models/db.py
Mode: slice
Offset: 1
Limit: 400
Indentation: {
  "anchor_line": 1,
  "max_levels": 0,
  "max_lines": 0,
  "include_siblings": false,
  "include_header": false
}

---

**User:**

[Tool]
File: README.md
1 | # quiz-factory
[Tool]
File: backend/main.py
 1 | """Quiz Factory — FastAPI-приложение.
 2 | 
 3 | Точка входа: создание приложения, CORS и подключение роутеров.
 4 | Сами роуты живут в пакете ``routers/``, схемы запросов — в ``schemas.py``,
 5 | доступ к данным — в пакете ``models/``.
 6 | 
 7 | Запуск: ``uvicorn main:app --reload`` из папки backend/.
 8 | """
 9 | 
10 | from contextlib import asynccontextmanager
11 | 
12 | import uvicorn
13 | from fastapi import FastAPI
14 | from fastapi.middleware.cors import CORSMiddleware
15 | 
16 | import models
17 | from config import CORS_ORIGIN
18 | from routers import admin, health, level, quizzes
19 | 
20 | 
21 | @asynccontextmanager
22 | async def lifespan(app: FastAPI):
23 |     """Создаёт БД при старте приложения."""
24 |     models.init_db()
25 |     yield
26 | 
27 | 
28 | app = FastAPI(title="Quiz Factory API", version="1.0.0", lifespan=lifespan)
29 | 
30 | app.add_middleware(
31 |     CORSMiddleware,
32 |     allow_origins=[CORS_ORIGIN],
33 |     allow_credentials=True,
34 |     allow_methods=["*"],
35 |     allow_headers=["*"],
36 | )
37 | 
38 | app.include_router(health.router)
39 | app.include_router(quizzes.router)
40 | app.include_router(level.router)
41 | app.include_router(admin.router)
42 | 
43 | 
44 | if __name__ == "__main__":
45 |     uvicorn.run("main:app", host="127.0.0.1", port=8000, reload=True)
46 | 
[Tool]
File: backend/config.py
 1 | """Настройки приложения, читаемые из переменных окружения (.env).
 2 | 
 3 | Вынесено отдельно, чтобы роуты и точка входа не зависели друг от друга
 4 | напрямую (иначе возник бы циклический импорт).
 5 | """
 6 | 
 7 | import os
 8 | 
 9 | from dotenv import load_dotenv
10 | 
11 | import models
12 | 
13 | load_dotenv()
14 | 
15 | # Разрешённый источник для CORS.
16 | CORS_ORIGIN = os.getenv("CORS_ORIGIN", "http://localhost:5173")
17 | 
18 | # Режим администратора: включает эндпоинт генерации викторин.
19 | ADMIN_MODE = os.getenv("ADMIN_MODE", "false").strip().lower() == "true"
20 | 
21 | # Единственный пользователь приложения (без аутентификации).
22 | USER_ID = models.DEFAULT_USER_ID
23 | 
[Tool]
File: backend/models/level.py
  1 | """Работа с уровнем пользователя и журналом адаптации."""
  2 | 
  3 | from .db import (
  4 |     DEFAULT_LEVEL,
  5 |     DEFAULT_USER_ID,
  6 |     MAX_LEVEL,
  7 |     MIN_LEVEL,
  8 |     _now,
  9 |     get_connection,
 10 | )
 11 | 
 12 | 
 13 | def get_level(user_id: int = DEFAULT_USER_ID) -> int:
 14 |     """Возвращает текущий уровень пользователя (по умолчанию 3)."""
 15 |     conn = get_connection()
 16 |     try:
 17 |         row = conn.execute(
 18 |             "SELECT level FROM user_level WHERE user_id = ?", (user_id,)
 19 |         ).fetchone()
 20 |         return row["level"] if row else DEFAULT_LEVEL
 21 |     finally:
 22 |         conn.close()
 23 | 
 24 | 
 25 | def set_level(user_id: int, level: int) -> None:
 26 |     """Устанавливает уровень пользователя с ограничением 1..5."""
 27 |     level = max(MIN_LEVEL, min(MAX_LEVEL, int(level)))
 28 |     conn = get_connection()
 29 |     try:
 30 |         conn.execute(
 31 |             """
 32 |             INSERT INTO user_level (user_id, level, updated_at)
 33 |             VALUES (?, ?, ?)
 34 |             ON CONFLICT(user_id) DO UPDATE SET
 35 |                 level = excluded.level,
 36 |                 updated_at = excluded.updated_at
 37 |             """,
 38 |             (user_id, level, _now()),
 39 |         )
 40 |         conn.commit()
 41 |     finally:
 42 |         conn.close()
 43 | 
 44 | 
 45 | def level_to_difficulty(level: int) -> str:
 46 |     """Сопоставляет уровень пользователя и сложность викторины."""
 47 |     if level <= 2:
 48 |         return "easy"
 49 |     if level == 3:
 50 |         return "medium"
 51 |     return "hard"
 52 | 
 53 | 
 54 | def log_adaptation(
 55 |     user_id: int,
 56 |     quiz_id: int | None,
 57 |     old_level: int,
 58 |     new_level: int,
 59 |     reason: str,
 60 | ) -> None:
 61 |     """Пишет запись в журнал адаптации."""
 62 |     conn = get_connection()
 63 |     try:
 64 |         conn.execute(
 65 |             """
 66 |             INSERT INTO adaptation_log
 67 |                 (user_id, quiz_id, old_level, new_level, reason, created_at)
 68 |             VALUES (?, ?, ?, ?, ?, ?)
 69 |             """,
 70 |             (user_id, quiz_id, old_level, new_level, reason, _now()),
 71 |         )
 72 |         conn.commit()
 73 |     finally:
 74 |         conn.close()
 75 | 
 76 | 
 77 | def get_adaptation_log(
 78 |     user_id: int = DEFAULT_USER_ID, limit: int = 5
 79 | ) -> list[dict]:
 80 |     """Последние ``limit`` записей журнала адаптации (сначала новые)."""
 81 |     conn = get_connection()
 82 |     try:
 83 |         rows = conn.execute(
 84 |             """
 85 |             SELECT id, user_id, quiz_id, old_level, new_level,
 86 |                    reason, created_at
 87 |             FROM adaptation_log
 88 |             WHERE user_id = ?
 89 |             ORDER BY id DESC
 90 |             LIMIT ?
 91 |             """,
 92 |             (user_id, limit),
 93 |         ).fetchall()
 94 |         return [dict(row) for row in rows]
 95 |     finally:
 96 |         conn.close()
 97 | 
 98 | 
 99 | def reset(user_id: int = DEFAULT_USER_ID) -> int:
100 |     """Сбрасывает уровень к 3 и очищает журнал адаптации."""
101 |     conn = get_connection()
102 |     try:
103 |         conn.execute(
104 |             "DELETE FROM adaptation_log WHERE user_id = ?", (user_id,)
105 |         )
106 |         conn.execute(
107 |             "INSERT INTO user_level (user_id, level, updated_at) "
108 |             "VALUES (?, ?, ?) "
109 |             "ON CONFLICT(user_id) DO UPDATE SET "
110 |             "level = excluded.level, updated_at = excluded.updated_at",
111 |             (user_id, DEFAULT_LEVEL, _now()),
112 |         )
113 |         conn.commit()
114 |         return DEFAULT_LEVEL
115 |     finally:
116 |         conn.close()
117 | 
[Tool]
File: backend/models/quizzes.py
  1 | """Работа с викторинами, вопросами и результатами прохождения."""
  2 | 
  3 | import json
  4 | 
  5 | from .db import (
  6 |     _now,
  7 |     clamp_weight,
  8 |     difficulty_to_weight,
  9 |     get_connection,
 10 |     weight_to_difficulty,
 11 | )
 12 | 
 13 | 
 14 | def create_quiz(
 15 |     topic: str,
 16 |     difficulty: str,
 17 |     title: str,
 18 |     questions: list[dict],
 19 |     created_by: str = "admin",
 20 |     weight: float | None = None,
 21 | ) -> int:
 22 |     """Создаёт викторину с вопросами и возвращает её id.
 23 | 
 24 |     ``questions`` — список словарей вида
 25 |     ``{"question": str, "options": list[str], "correct": int,
 26 |     "explanation": str, "weight": float}`` (поле ``weight`` опционально).
 27 | 
 28 |     ``weight`` — стартовый вес сложности викторины. Если не задан,
 29 |     вычисляется по метке ``difficulty`` (easy → 1, medium → 3, hard → 5).
 30 |     """
 31 |     quiz_weight = clamp_weight(
 32 |         weight if weight is not None else difficulty_to_weight(difficulty)
 33 |     )
 34 |     default_question_weight = difficulty_to_weight(difficulty)
 35 | 
 36 |     conn = get_connection()
 37 |     try:
 38 |         cursor = conn.execute(
 39 |             """
 40 |             INSERT INTO quizzes
 41 |                 (topic, difficulty, title, weight, created_by, created_at)
 42 |             VALUES (?, ?, ?, ?, ?, ?)
 43 |             """,
 44 |             (topic, difficulty, title, quiz_weight, created_by, _now()),
 45 |         )
 46 |         quiz_id = cursor.lastrowid or 0
 47 |         for q in questions:
 48 |             try:
 49 |                 question_weight = clamp_weight(
 50 |                     q.get("weight", default_question_weight)
 51 |                 )
 52 |             except (TypeError, ValueError):
 53 |                 question_weight = default_question_weight
 54 |             conn.execute(
 55 |                 """
 56 |                 INSERT INTO questions
 57 |                     (quiz_id, question, options, correct, explanation,
 58 |                      weight)
 59 |                 VALUES (?, ?, ?, ?, ?, ?)
 60 |                 """,
 61 |                 (
 62 |                     quiz_id,
 63 |                     q["question"],
 64 |                     json.dumps(q["options"], ensure_ascii=False),
 65 |                     int(q["correct"]),
 66 |                     q.get("explanation", ""),
 67 |                     question_weight,
 68 |                 ),
 69 |             )
 70 |         conn.commit()
 71 |         return quiz_id
 72 |     finally:
 73 |         conn.close()
 74 | 
 75 | 
 76 | def get_quizzes() -> list[dict]:
 77 |     """Все викторины с количеством вопросов и числом прохождений.
 78 | 
 79 |     ``plays`` — количество записей в ``quiz_results`` для викторины, т.е.
 80 |     мера популярности. ``COUNT(DISTINCT ...)`` защищает от дублирования
 81 |     строк из-за двух LEFT JOIN.
 82 |     """
 83 |     conn = get_connection()
 84 |     try:
 85 |         rows = conn.execute(
 86 |             """
 87 |             SELECT q.id, q.topic, q.difficulty, q.title, q.weight,
 88 |                    q.created_by, q.created_at,
 89 |                    COUNT(DISTINCT qu.id) AS question_count,
 90 |                    COUNT(DISTINCT r.id)  AS plays
 91 |             FROM quizzes q
 92 |             LEFT JOIN questions qu ON qu.quiz_id = q.id
 93 |             LEFT JOIN quiz_results r ON r.quiz_id = q.id
 94 |             GROUP BY q.id
 95 |             ORDER BY q.created_at DESC, q.id DESC
 96 |             """
 97 |         ).fetchall()
 98 |         return [dict(row) for row in rows]
 99 |     finally:
100 |         conn.close()
101 | 
102 | 
103 | def get_quiz(quiz_id: int) -> dict | None:
104 |     """Метаданные викторины по id или ``None``."""
105 |     conn = get_connection()
106 |     try:
107 |         row = conn.execute(
108 |             "SELECT id, topic, difficulty, title, weight, created_by, "
109 |             "created_at "
110 |             "FROM quizzes WHERE id = ?",
111 |             (quiz_id,),
112 |         ).fetchone()
113 |         return dict(row) if row else None
114 |     finally:
115 |         conn.close()
116 | 
117 | 
118 | def get_questions(quiz_id: int, include_answers: bool = False) -> list[dict]:
119 |     """Вопросы викторины.
120 | 
121 |     При ``include_answers=False`` правильные ответы и пояснения не отдаются
122 |     (для клиента); при ``True`` возвращаются полностью (для проверки).
123 |     """
124 |     conn = get_connection()
125 |     try:
126 |         rows = conn.execute(
127 |             "SELECT id, question, options, correct, explanation, weight "
128 |             "FROM questions WHERE quiz_id = ? ORDER BY id",
129 |             (quiz_id,),
130 |         ).fetchall()
131 |     finally:
132 |         conn.close()
133 | 
134 |     result: list[dict] = []
135 |     for row in rows:
136 |         item = {
137 |             "id": row["id"],
138 |             "question": row["question"],
139 |             "options": json.loads(row["options"]),
140 |             "weight": row["weight"],
141 |         }
142 |         if include_answers:
143 |             item["correct"] = row["correct"]
144 |             item["explanation"] = row["explanation"]
145 |         result.append(item)
146 |     return result
147 | 
148 | 
149 | def save_result(quiz_id: int, user_id: int, total: int, correct: int) -> int:
150 |     """Сохраняет результат прохождения, возвращает id записи."""
151 |     conn = get_connection()
152 |     try:
153 |         cursor = conn.execute(
154 |             """
155 |             INSERT INTO quiz_results
156 |                 (quiz_id, user_id, total, correct, created_at)
157 |             VALUES (?, ?, ?, ?, ?)
158 |             """,
159 |             (quiz_id, user_id, total, correct, _now()),
160 |         )
161 |         conn.commit()
162 |         return cursor.lastrowid or 0
163 |     finally:
164 |         conn.close()
165 | 
166 | 
167 | def update_quiz_weight(
168 |     quiz_id: int, new_weight: float, reason: str
169 | ) -> tuple[float, float] | None:
170 |     """Меняет вес сложности викторины и пишет запись в журнал весов.
171 | 
172 |     Возвращает ``(old_weight, new_weight)`` или ``None``, если викторины
173 |     нет. Метка ``difficulty`` синхронизируется с новым весом, чтобы
174 |     каталог отображал актуальную сложность.
175 |     """
176 |     conn = get_connection()
177 |     try:
178 |         row = conn.execute(
179 |             "SELECT weight FROM quizzes WHERE id = ?", (quiz_id,)
180 |         ).fetchone()
181 |         if row is None:
182 |             return None
183 |         old_weight = float(row["weight"])
184 |         clamped = clamp_weight(new_weight)
185 |         conn.execute(
186 |             "UPDATE quizzes SET weight = ?, difficulty = ? WHERE id = ?",
187 |             (clamped, weight_to_difficulty(clamped), quiz_id),
188 |         )
189 |         conn.execute(
190 |             """
191 |             INSERT INTO quiz_weight_log
192 |                 (quiz_id, old_weight, new_weight, reason, created_at)
193 |             VALUES (?, ?, ?, ?, ?)
194 |             """,
195 |             (quiz_id, old_weight, clamped, reason, _now()),
196 |         )
197 |         conn.commit()
198 |         return old_weight, clamped
199 |     finally:
200 |         conn.close()
201 | 
202 | 
203 | def get_weight_log(quiz_id: int, limit: int = 5) -> list[dict]:
204 |     """Последние ``limit`` изменений веса викторины (сначала новые)."""
205 |     conn = get_connection()
206 |     try:
207 |         rows = conn.execute(
208 |             """
209 |             SELECT id, quiz_id, old_weight, new_weight, reason, created_at
210 |             FROM quiz_weight_log
211 |             WHERE quiz_id = ?
212 |             ORDER BY id DESC
213 |             LIMIT ?
214 |             """,
215 |             (quiz_id, limit),
216 |         ).fetchall()
217 |         return [dict(row) for row in rows]
218 |     finally:
219 |         conn.close()
220 | 
[Tool]
File: backend/models/db.py
  1 | """Базовый слой доступа к данным Quiz Factory.
  2 | 
  3 | Используется стандартный модуль ``sqlite3`` без ORM. Здесь живут константы
  4 | уровня, подключение к БД и создание схемы.
  5 | """
  6 | 
  7 | import os
  8 | import sqlite3
  9 | from datetime import datetime, timezone
 10 | from pathlib import Path
 11 | 
 12 | from dotenv import load_dotenv
 13 | 
 14 | # Загружаем переменные окружения из backend/.env (если файл есть).
 15 | load_dotenv()
 16 | 
 17 | # --- Константы ---------------------------------------------------------------
 18 | 
 19 | # Единственный пользователь приложения.
 20 | DEFAULT_USER_ID = 1
 21 | 
 22 | # Стартовый и границы уровня.
 23 | DEFAULT_LEVEL = 3
 24 | MIN_LEVEL = 1
 25 | MAX_LEVEL = 5
 26 | 
 27 | # --- Весы сложности ----------------------------------------------------------
 28 | 
 29 | # Числовой вес, соответствующий меткам сложности easy/medium/hard.
 30 | DIFFICULTY_WEIGHTS = {"easy": 1.0, "medium": 3.0, "hard": 5.0}
 31 | 
 32 | # Границы веса и шаг его изменения при адаптации после прохождения.
 33 | WEIGHT_MIN = 1.0
 34 | WEIGHT_MAX = 5.0
 35 | WEIGHT_STEP = 0.5
 36 | DEFAULT_WEIGHT = DIFFICULTY_WEIGHTS["medium"]
 37 | 
 38 | # Пороги перевода числового веса обратно в метку сложности.
 39 | _EASY_MAX_WEIGHT = 2.5
 40 | _MEDIUM_MAX_WEIGHT = 4.0
 41 | 
 42 | # Абсолютный путь к БД: относительный DB_PATH считается от папки backend/.
 43 | _BASE_DIR = Path(__file__).resolve().parent.parent
 44 | _db_path_env = os.getenv("DB_PATH", "quiz.db")
 45 | if os.path.isabs(_db_path_env):
 46 |     DB_PATH = _db_path_env
 47 | else:
 48 |     DB_PATH = str(_BASE_DIR / _db_path_env)
 49 | 
 50 | 
 51 | # --- Служебные функции -------------------------------------------------------
 52 | 
 53 | def _now() -> str:
 54 |     """Текущее время в ISO 8601 (UTC)."""
 55 |     return datetime.now(timezone.utc).isoformat()
 56 | 
 57 | 
 58 | def clamp_weight(weight: float) -> float:
 59 |     """Ограничивает вес сложности диапазоном [WEIGHT_MIN, WEIGHT_MAX]."""
 60 |     return max(WEIGHT_MIN, min(WEIGHT_MAX, float(weight)))
 61 | 
 62 | 
 63 | def difficulty_to_weight(difficulty: str | None) -> float:
 64 |     """Числовой вес сложности по метке easy/medium/hard.
 65 | 
 66 |     Неизвестная или пустая метка трактуется как ``medium``.
 67 |     """
 68 |     key = (difficulty or "").strip().lower()
 69 |     return DIFFICULTY_WEIGHTS.get(key, DEFAULT_WEIGHT)
 70 | 
 71 | 
 72 | def weight_to_difficulty(weight: float) -> str:
 73 |     """Метка сложности (easy/medium/hard) по числовому весу."""
 74 |     value = clamp_weight(weight)
 75 |     if value < _EASY_MAX_WEIGHT:
 76 |         return "easy"
 77 |     if value < _MEDIUM_MAX_WEIGHT:
 78 |         return "medium"
 79 |     return "hard"
 80 | 
 81 | 
 82 | def get_connection() -> sqlite3.Connection:
 83 |     """Новое соединение с БД (по одному на вызов — безопасно в потоках)."""
 84 |     conn = sqlite3.connect(DB_PATH)
 85 |     conn.row_factory = sqlite3.Row
 86 |     conn.execute("PRAGMA foreign_keys = ON")
 87 |     return conn
 88 | 
 89 | 
 90 | def _ensure_column(
 91 |     conn: sqlite3.Connection, table: str, column: str, ddl: str
 92 | ) -> bool:
 93 |     """Добавляет колонку, если её нет. Возвращает ``True`` при добавлении."""
 94 |     existing = {
 95 |         row["name"] for row in conn.execute(f"PRAGMA table_info({table})")
 96 |     }
 97 |     if column in existing:
 98 |         return False
 99 |     conn.execute(f"ALTER TABLE {table} ADD COLUMN {ddl}")
100 |     return True
101 | 
102 | 
103 | def init_db() -> None:
104 |     """Создаёт таблицы и гарантирует наличие записи уровня пользователя."""
105 |     conn = get_connection()
106 |     try:
107 |         conn.executescript(
108 |             """
109 |             CREATE TABLE IF NOT EXISTS quizzes (
110 |                 id          INTEGER PRIMARY KEY AUTOINCREMENT,
111 |                 topic       TEXT    NOT NULL,
112 |                 difficulty  TEXT    NOT NULL,
113 |                 title       TEXT    NOT NULL,
114 |                 weight      REAL    NOT NULL DEFAULT 3.0,
115 |                 created_by  TEXT    NOT NULL DEFAULT 'admin',
116 |                 created_at  TEXT    NOT NULL
117 |             );
118 | 
119 |             CREATE TABLE IF NOT EXISTS questions (
120 |                 id          INTEGER PRIMARY KEY AUTOINCREMENT,
121 |                 quiz_id     INTEGER NOT NULL,
122 |                 question    TEXT    NOT NULL,
123 |                 options     TEXT    NOT NULL,   -- JSON-массив вариантов
124 |                 correct     INTEGER NOT NULL,   -- индекс правильного варианта
125 |                 explanation TEXT,
126 |                 -- вес сложности вопроса (1..5)
127 |                 weight      REAL    NOT NULL DEFAULT 3.0,
128 |                 FOREIGN KEY (quiz_id) REFERENCES quizzes (id) ON DELETE CASCADE
129 |             );
130 | 
131 |             CREATE TABLE IF NOT EXISTS quiz_results (
132 |                 id         INTEGER PRIMARY KEY AUTOINCREMENT,
133 |                 quiz_id    INTEGER NOT NULL,
134 |                 user_id    INTEGER NOT NULL,
135 |                 total      INTEGER NOT NULL,
136 |                 correct    INTEGER NOT NULL,
137 |                 created_at TEXT    NOT NULL,
138 |                 FOREIGN KEY (quiz_id) REFERENCES quizzes (id) ON DELETE CASCADE
139 |             );
140 | 
141 |             CREATE TABLE IF NOT EXISTS user_level (
142 |                 user_id    INTEGER PRIMARY KEY,
143 |                 level      INTEGER NOT NULL,
144 |                 updated_at TEXT    NOT NULL
145 |             );
146 | 
147 |             CREATE TABLE IF NOT EXISTS adaptation_log (
148 |                 id         INTEGER PRIMARY KEY AUTOINCREMENT,
149 |                 user_id    INTEGER NOT NULL,
150 |                 quiz_id    INTEGER,
151 |                 old_level  INTEGER NOT NULL,
152 |                 new_level  INTEGER NOT NULL,
153 |                 reason     TEXT    NOT NULL,
154 |                 created_at TEXT    NOT NULL
155 |             );
156 | 
157 |             CREATE TABLE IF NOT EXISTS quiz_weight_log (
158 |                 id         INTEGER PRIMARY KEY AUTOINCREMENT,
159 |                 quiz_id    INTEGER NOT NULL,
160 |                 old_weight REAL    NOT NULL,
161 |                 new_weight REAL    NOT NULL,
162 |                 reason     TEXT    NOT NULL,
163 |                 created_at TEXT    NOT NULL,
164 |                 FOREIGN KEY (quiz_id) REFERENCES quizzes (id) ON DELETE CASCADE
165 |             );
166 |             """
167 |         )
168 | 
169 |         # Миграция для баз, созданных до появления весов сложности:
170 |         # добавляем колонку и заполняем её весом из метки difficulty.
171 |         if _ensure_column(
172 |             conn, "quizzes", "weight", "weight REAL NOT NULL DEFAULT 3.0"
173 |         ):
174 |             conn.execute(
175 |                 "UPDATE quizzes SET weight = CASE difficulty "
176 |                 "WHEN 'easy' THEN 1.0 WHEN 'hard' THEN 5.0 ELSE 3.0 END"
177 |             )
178 |         if _ensure_column(
179 |             conn, "questions", "weight", "weight REAL NOT NULL DEFAULT 3.0"
180 |         ):
181 |             conn.execute(
182 |                 "UPDATE questions SET weight = ("
183 |                 "SELECT CASE q.difficulty "
184 |                 "WHEN 'easy' THEN 1.0 WHEN 'hard' THEN 5.0 ELSE 3.0 END "
185 |                 "FROM quizzes q WHERE q.id = questions.quiz_id)"
186 |             )
187 | 
188 |         conn.execute(
189 |             "INSERT OR IGNORE INTO user_level (user_id, level, updated_at) "
190 |             "VALUES (?, ?, ?)",
191 |             (DEFAULT_USER_ID, DEFAULT_LEVEL, _now()),
192 |         )
193 |         conn.commit()
194 |     finally:
195 |         conn.close()
196 | 
<environment_details>
# VSCode Visible Files
AGENTS.md

# VSCode Open Tabs
frontend/src/components/QuizPlayer.jsx,backend/_smoke_test2.py,AGENTS.md

# Actively Running Terminals
## Terminal 2 (Active)
### Working Directory: `c:/Dev/quiz-factory/backend`
### Original command: `python -m uvicorn main:app --host 127.0.0.1 --port 8000`
## Terminal 3 (Active)
### Working Directory: `c:\Dev\quiz-factory\frontend`
### Original command: `npm run dev`

# Current Time
Current time in ISO 8601 UTC format: 2026-12-15T18:33:43.214Z
User time zone: Europe/Moscow, UTC+3:00

# Current Mode
<slug>code</slug>
<name>💻 Code</name>
<model>default</model>
You have not created a todo list yet. Create one with `update_todo_list` if your task is complicated or involves multiple steps.
</environment_details>

---

**Assistant:**

[Reasoning]
The project has evolved beyond the AGENTS.md description - there's now a weight system. Let me read the routers to understand the full adaptation logic, especially quizzes.py router (submit logic), level.py, admin.py, and ai_service.py, schemas.py, seed_data.py, .env.example, requirements.txt, frontend api.js, package.json, vite.config.js.

Let me read those.
The project has a weight-based adaptation system beyond the initial spec. Let me read the routers and remaining files to document it accurately.


[Tool Use: read_file]
Path: backend/routers/quizzes.py
Mode: slice
Offset: 1
Limit: 500
Indentation: {
  "anchor_line": 1,
  "max_levels": 0,
  "max_lines": 0,
  "include_siblings": false,
  "include_header": false
}
[Tool Use: read_file]
Path: backend/routers/level.py
Mode: slice
Offset: 1
Limit: 300
Indentation: {
  "anchor_line": 1,
  "max_levels": 0,
  "max_lines": 0,
  "include_siblings": false,
  "include_header": false
}
[Tool Use: read_file]
Path: backend/routers/admin.py
Mode: slice
Offset: 1
Limit: 300
Indentation: {
  "anchor_line": 1,
  "max_levels": 0,
  "max_lines": 0,
  "include_siblings": false,
  "include_header": false
}
[Tool Use: read_file]
Path: backend/schemas.py
Mode: slice
Offset: 1
Limit: 400
Indentation: {
  "anchor_line": 1,
  "max_levels": 0,
  "max_lines": 0,
  "include_siblings": false,
  "include_header": false
}
[Tool Use: read_file]
Path: backend/routers/health.py
Mode: slice
Offset: 1
Limit: 300
Indentation: {
  "anchor_line": 1,
  "max_levels": 0,
  "max_lines": 0,
  "include_siblings": false,
  "include_header": false
}
[Tool Use: read_file]
Path: backend/.env.example
Mode: slice
Offset: 1
Limit: 200
Indentation: {
  "anchor_line": 1,
  "max_levels": 0,
  "max_lines": 0,
  "include_siblings": false,
  "include_header": false
}
[Tool Use: read_file]
Path: backend/requirements.txt
Mode: slice
Offset: 1
Limit: 100
Indentation: {
  "anchor_line": 1,
  "max_levels": 0,
  "max_lines": 0,
  "include_siblings": false,
  "include_header": false
}
[Tool Use: read_file]
Path: backend/ai_service.py
Mode: slice
Offset: 1
Limit: 400
Indentation: {
  "anchor_line": 1,
  "max_levels": 0,
  "max_lines": 0,
  "include_siblings": false,
  "include_header": false
}

---

**User:**

[Tool]
File: backend/routers/quizzes.py
  1 | """Роуты каталога викторин: список, получение и прохождение."""
  2 | 
  3 | from fastapi import APIRouter, HTTPException
  4 | 
  5 | import models
  6 | from config import USER_ID
  7 | from schemas import SubmitRequest
  8 | 
  9 | router = APIRouter(tags=["quizzes"])
 10 | 
 11 | # Допуск: насколько вес викторины может отличаться от веса пользователя,
 12 | # чтобы викторина считалась рекомендованной.
 13 | RECOMMEND_TOLERANCE = 1.0
 14 | 
 15 | # Режимы сортировки каталога викторин.
 16 | SORT_EASY_TO_HARD = "easy_to_hard"
 17 | SORT_HARD_TO_EASY = "hard_to_easy"
 18 | SORT_LEVEL_FIRST = "level_first"
 19 | SORT_OPTIONS = {SORT_EASY_TO_HARD, SORT_HARD_TO_EASY, SORT_LEVEL_FIRST}
 20 | 
 21 | 
 22 | # --- Адаптация ---------------------------------------------------------------
 23 | 
 24 | def _adaptation_reason(rate: float) -> str:
 25 |     """Причина изменения уровня для журнала."""
 26 |     return f"correct_rate={round(rate * 100)}%"
 27 | 
 28 | 
 29 | def _compute_new_level(old_level: int, rate: float) -> int:
 30 |     """Правила изменения уровня по доле правильных ответов."""
 31 |     if rate > 0.8:
 32 |         return min(models.MAX_LEVEL, old_level + 1)
 33 |     if rate < 0.5:
 34 |         return max(models.MIN_LEVEL, old_level - 1)
 35 |     return old_level
 36 | 
 37 | 
 38 | def _compute_new_weight(old_weight: float, rate: float) -> float:
 39 |     """Калибровка веса сложности викторины по результату прохождения.
 40 | 
 41 |     Вес отражает фактическую сложность викторины и обновляется глобально
 42 |     (для всех пользователей) по принципу «как показал себя результат»:
 43 | 
 44 |     - много правильных ответов (rate > 0.8) — викторина оказалась проще,
 45 |       чем считалось, вес уменьшается;
 46 |     - мало правильных ответов (rate < 0.5) — викторина сложнее, вес
 47 |       увеличивается;
 48 |     - иначе вес не меняется.
 49 | 
 50 |     Так вес сходится к реальной сложности: пройденный без ошибок «сложный»
 51 |     тест опускается по весам, а заваленный «лёгкий» — поднимается.
 52 |     """
 53 |     if rate > 0.8:
 54 |         return models.clamp_weight(old_weight - models.WEIGHT_STEP)
 55 |     if rate < 0.5:
 56 |         return models.clamp_weight(old_weight + models.WEIGHT_STEP)
 57 |     return old_weight
 58 | 
 59 | 
 60 | @router.get("/api/quizzes")
 61 | def list_quizzes(
 62 |     limit: int | None = None,
 63 |     offset: int = 0,
 64 |     sort: str = SORT_EASY_TO_HARD,
 65 | ) -> list[dict]:
 66 |     """Список викторин с выбором порядка сортировки по весам сложности.
 67 | 
 68 |     Каждый элемент каталога содержит числовой ``weight`` — вес сложности
 69 |     викторины, который динамически меняется после прохождений.
 70 | 
 71 |     Режимы ``sort``:
 72 | 
 73 |     - ``easy_to_hard`` (по умолчанию) — по возрастанию веса;
 74 |     - ``hard_to_easy`` — по убыванию веса;
 75 |     - ``level_first`` — сначала викторины, близкие к уровню пользователя
 76 |       (``recommended=true``), затем по близости веса к уровню.
 77 | 
 78 |     Пользователь считается «на уровне веса L» (L = его уровень 1..5).
 79 |     Поле ``recommended`` = ``true``, если вес викторины отличается от
 80 |     уровня пользователя не более чем на ``RECOMMEND_TOLERANCE``.
 81 | 
 82 |     Внутри группы сверху оказываются самые популярные (по числу
 83 |     прохождений ``plays``), затем свежие.
 84 | 
 85 |     ``limit`` и ``offset`` обеспечивают постраничную выдачу для
 86 |     бесконечной прокрутки: фронтенд запрашивает по 20 штук.
 87 |     """
 88 |     if sort not in SORT_OPTIONS:
 89 |         sort = SORT_EASY_TO_HARD
 90 | 
 91 |     level = models.get_level(USER_ID)
 92 |     target_weight = float(level)
 93 | 
 94 |     quizzes = models.get_quizzes()
 95 |     for quiz in quizzes:
 96 |         quiz["recommended"] = (
 97 |             abs(float(quiz["weight"]) - target_weight) <= RECOMMEND_TOLERANCE
 98 |         )
 99 | 
100 |     # Сначала популярные и свежие (вторичный ключ), затем стабильная
101 |     # сортировка по основному критерию выбранного режима (по весам).
102 |     quizzes.sort(key=lambda q: (q["plays"], q["created_at"]), reverse=True)
103 |     if sort == SORT_HARD_TO_EASY:
104 |         quizzes.sort(key=lambda q: float(q["weight"]), reverse=True)
105 |     elif sort == SORT_LEVEL_FIRST:
106 |         quizzes.sort(
107 |             key=lambda q: (
108 |                 q["recommended"],
109 |                 -abs(float(q["weight"]) - target_weight),
110 |             ),
111 |             reverse=True,
112 |         )
113 |     else:  # SORT_EASY_TO_HARD
114 |         quizzes.sort(key=lambda q: float(q["weight"]))
115 | 
116 |     if offset > 0:
117 |         quizzes = quizzes[offset:]
118 |     if limit is not None:
119 |         quizzes = quizzes[:limit]
120 | 
121 |     return [
122 |         {
123 |             "id": quiz["id"],
124 |             "topic": quiz["topic"],
125 |             "difficulty": quiz["difficulty"],
126 |             "title": quiz["title"],
127 |             "weight": round(float(quiz["weight"]), 2),
128 |             "recommended": quiz["recommended"],
129 |             "question_count": quiz["question_count"],
130 |             "plays": quiz["plays"],
131 |             "created_at": quiz["created_at"],
132 |         }
133 |         for quiz in quizzes
134 |     ]
135 | 
136 | 
137 | @router.get("/api/quizzes/{quiz_id}")
138 | def get_quiz(quiz_id: int) -> dict:
139 |     """Викторина с вопросами без правильных ответов."""
140 |     quiz = models.get_quiz(quiz_id)
141 |     if quiz is None:
142 |         raise HTTPException(status_code=404, detail="Викторина не найдена")
143 | 
144 |     questions = models.get_questions(quiz_id, include_answers=False)
145 |     return {
146 |         "id": quiz["id"],
147 |         "topic": quiz["topic"],
148 |         "difficulty": quiz["difficulty"],
149 |         "title": quiz["title"],
150 |         "weight": round(float(quiz["weight"]), 2),
151 |         "created_at": quiz["created_at"],
152 |         "questions": questions,
153 |         "weight_history": models.get_weight_log(quiz_id, 3),
154 |     }
155 | 
156 | 
157 | @router.post("/api/quizzes/{quiz_id}/submit")
158 | def submit_quiz(quiz_id: int, payload: SubmitRequest) -> dict:
159 |     """Проверка ответов, сохранение результата и адаптация уровня."""
160 |     quiz = models.get_quiz(quiz_id)
161 |     if quiz is None:
162 |         raise HTTPException(status_code=404, detail="Викторина не найдена")
163 | 
164 |     questions = models.get_questions(quiz_id, include_answers=True)
165 |     if not questions:
166 |         raise HTTPException(
167 |             status_code=400, detail="В викторине нет вопросов"
168 |         )
169 | 
170 |     answers_map = {item.question_id: item.selected for item in payload.answers}
171 | 
172 |     total = len(questions)
173 |     correct = 0
174 |     review: list[dict] = []
175 |     for question in questions:
176 |         selected = answers_map.get(question["id"])
177 |         selected_index = int(selected) if selected is not None else -1
178 |         is_correct = selected_index == question["correct"]
179 |         if is_correct:
180 |             correct += 1
181 |         review.append(
182 |             {
183 |                 "question_id": question["id"],
184 |                 "question": question["question"],
185 |                 "options": question["options"],
186 |                 "correct": question["correct"],
187 |                 "selected": selected_index,
188 |                 "is_correct": is_correct,
189 |                 "explanation": question.get("explanation") or "",
190 |             }
191 |         )
192 | 
193 |     percent = round(correct / total * 100, 1)
194 |     rate = correct / total
195 |     reason = _adaptation_reason(rate)
196 | 
197 |     # Адаптация уровня пользователя.
198 |     old_level = models.get_level(USER_ID)
199 |     new_level = _compute_new_level(old_level, rate)
200 | 
201 |     if new_level != old_level:
202 |         models.log_adaptation(
203 |             USER_ID, quiz_id, old_level, new_level, reason
204 |         )
205 |         models.set_level(USER_ID, new_level)
206 |         direction = "повышен" if new_level > old_level else "понижен"
207 |         changes = f"Уровень {direction}: {old_level} → {new_level}"
208 |     else:
209 |         changes = f"Уровень не изменился: {old_level}"
210 | 
211 |     # Глобальная адаптация веса сложности самой викторины.
212 |     old_weight = float(quiz["weight"])
213 |     new_weight = _compute_new_weight(old_weight, rate)
214 |     if new_weight != old_weight:
215 |         models.update_quiz_weight(quiz_id, new_weight, reason)
216 |         weight_changes = (
217 |             f"Вес сложности: {old_weight:g} → {new_weight:g}"
218 |         )
219 |     else:
220 |         weight_changes = f"Вес сложности не изменился: {old_weight:g}"
221 | 
222 |     models.save_result(quiz_id, USER_ID, total, correct)
223 | 
224 |     return {
225 |         "quiz_id": quiz_id,
226 |         "total": total,
227 |         "correct": correct,
228 |         "percent": percent,
229 |         "correct_rate": round(rate, 2),
230 |         "old_level": old_level,
231 |         "new_level": new_level,
232 |         "changes": changes,
233 |         "old_weight": round(old_weight, 2),
234 |         "new_weight": round(new_weight, 2),
235 |         "weight_changes": weight_changes,
236 |         "review": review,
237 |     }
238 | 
[Tool]
File: backend/routers/level.py
 1 | """Роуты уровня пользователя и сброса адаптации."""
 2 | 
 3 | from fastapi import APIRouter
 4 | 
 5 | import models
 6 | from config import USER_ID
 7 | 
 8 | router = APIRouter(tags=["level"])
 9 | 
10 | 
11 | @router.get("/api/level")
12 | def get_level() -> dict:
13 |     """Текущий уровень пользователя и последние 5 записей журнала."""
14 |     level = models.get_level(USER_ID)
15 |     return {
16 |         "user_id": USER_ID,
17 |         "level": level,
18 |         "difficulty": models.level_to_difficulty(level),
19 |         "log": models.get_adaptation_log(USER_ID, 5),
20 |     }
21 | 
22 | 
23 | @router.post("/api/reset")
24 | def reset() -> dict:
25 |     """Сброс уровня к 3 и очистка журнала адаптации."""
26 |     level = models.reset(USER_ID)
27 |     return {"level": level, "message": "Уровень сброшен к 3"}
28 | 
[Tool]
File: backend/routers/admin.py
 1 | """Админский роут генерации викторин через AI."""
 2 | 
 3 | from fastapi import APIRouter, HTTPException
 4 | 
 5 | import ai_service
 6 | import models
 7 | from config import ADMIN_MODE
 8 | from schemas import GenerateRequest
 9 | 
10 | router = APIRouter(tags=["admin"])
11 | 
12 | 
13 | @router.post("/api/admin/generate")
14 | def admin_generate(payload: GenerateRequest) -> dict:
15 |     """Генерация викторины через AI (только при ADMIN_MODE=true)."""
16 |     if not ADMIN_MODE:
17 |         raise HTTPException(
18 |             status_code=403, detail="ADMIN_MODE выключен"
19 |         )
20 | 
21 |     result = ai_service.generate_quiz(
22 |         topic=payload.topic,
23 |         difficulty=payload.difficulty,
24 |         count=payload.count,
25 |         title=payload.title,
26 |     )
27 | 
28 |     questions = result["questions"]
29 |     if not questions:
30 |         raise HTTPException(
31 |             status_code=502, detail="Не удалось сгенерировать вопросы"
32 |         )
33 | 
34 |     quiz_id = models.create_quiz(
35 |         topic=result["topic"],
36 |         difficulty=result["difficulty"],
37 |         title=result["title"],
38 |         questions=questions,
39 |         weight=result.get("weight"),
40 |     )
41 | 
42 |     return {
43 |         "id": quiz_id,
44 |         "topic": result["topic"],
45 |         "difficulty": result["difficulty"],
46 |         "title": result["title"],
47 |         "weight": round(float(result.get("weight", models.DEFAULT_WEIGHT)), 2),
48 |         "count": len(questions),
49 |         "source": result["source"],
50 |     }
51 | 
[Tool]
File: backend/schemas.py
 1 | """Pydantic-схемы запросов Quiz Factory."""
 2 | 
 3 | from pydantic import BaseModel, Field
 4 | 
 5 | 
 6 | class AnswerItem(BaseModel):
 7 |     """Один ответ пользователя."""
 8 | 
 9 |     question_id: int
10 |     selected: int
11 | 
12 | 
13 | class SubmitRequest(BaseModel):
14 |     """Тело запроса на прохождение викторины."""
15 | 
16 |     answers: list[AnswerItem] = Field(default_factory=list)
17 | 
18 | 
19 | class GenerateRequest(BaseModel):
20 |     """Тело запроса на генерацию викторины (админ)."""
21 | 
22 |     topic: str
23 |     difficulty: str = "medium"
24 |     count: int = 5
25 |     title: str | None = None
26 | 
[Tool]
File: backend/routers/health.py
 1 | """Служебный роут проверки доступности сервиса."""
 2 | 
 3 | from fastapi import APIRouter
 4 | 
 5 | from config import ADMIN_MODE
 6 | 
 7 | router = APIRouter(tags=["service"])
 8 | 
 9 | 
10 | @router.get("/api/health")
11 | def health() -> dict:
12 |     """Проверка доступности сервиса."""
13 |     return {"status": "ok", "admin_mode": ADMIN_MODE}
14 | 
[Tool]
File: backend/.env.example
 1 | # Quiz Factory — конфигурация backend
 2 | # Скопируйте этот файл в .env и заполните значения.
 3 | # Файл .env исключён из репозитория — секреты не коммитить.
 4 | 
 5 | # Флаг доступа к админ-эндпоинту POST /api/admin/generate
 6 | ADMIN_MODE=true
 7 | 
 8 | # AI-провайдер (DeepSeek через proxyapi.ru)
 9 | # API-токен пока не задан — заполните перед реальной генерацией
10 | API_TOKEN=
11 | BASE_URL=https://proxyapi.ru/
12 | 
13 | # Модель генерации вопросов (DeepSeek V4.1 Flash)
14 | AI_MODEL=deepseek-v4-flash
15 | 
16 | # Параметры запроса к AI
17 | AI_TIMEOUT=60
18 | AI_TEMPERATURE=0.7
19 | 
20 | # Fallback-источник вопросов (OpenTDB) при недоступности AI
21 | OPENTDB_URL=https://opentdb.com/api.php
22 | 
23 | # SQLite
24 | DB_PATH=quiz.db
25 | 
26 | # CORS: разрешённый origin фронтенда
27 | CORS_ORIGIN=http://localhost:5173
28 | 
[Tool]
File: backend/requirements.txt
 1 | annotated-doc==0.0.7
 2 | annotated-types==0.8.0
 3 | anyio==4.16.0
 4 | certifi==2026.11.20
 5 | click==8.5.1
 6 | fastapi==0.168.1
 7 | h11==0.16.0
 8 | httpcore==1.0.9
 9 | httpx==0.29.0
10 | idna==3.22
11 | opentelemetry-api==1.46.1
12 | pydantic==2.14.4
13 | pydantic_core==2.50.5
14 | python-dotenv==1.2.4
15 | starlette==1.10.0
16 | typing-inspection==0.4.5
17 | typing_extensions==4.16.0
18 | uvicorn==0.57.0
19 | 
[Tool]
File: backend/ai_service.py
  1 | """Генерация вопросов викторин.
  2 | 
  3 | Основной источник — DeepSeek (OpenAI-совместимый API через proxyapi.ru).
  4 | Если токен не задан или запрос к AI не удался, используется fallback —
  5 | OpenTDB (https://opentdb.com). Модуль не зависит от FastAPI.
  6 | """
  7 | 
  8 | import html
  9 | import json
 10 | import os
 11 | import random
 12 | import re
 13 | 
 14 | import httpx
 15 | from dotenv import load_dotenv
 16 | 
 17 | from models.db import (
 18 |     WEIGHT_MAX,
 19 |     WEIGHT_MIN,
 20 |     clamp_weight,
 21 |     difficulty_to_weight,
 22 | )
 23 | 
 24 | load_dotenv()
 25 | 
 26 | API_TOKEN = os.getenv("API_TOKEN", "").strip()
 27 | BASE_URL = os.getenv("BASE_URL", "https://proxyapi.ru/").strip()
 28 | AI_MODEL = os.getenv("AI_MODEL", "deepseek-v4-flash").strip()
 29 | AI_TIMEOUT = float(os.getenv("AI_TIMEOUT", "60"))
 30 | AI_TEMPERATURE = float(os.getenv("AI_TEMPERATURE", "0.7"))
 31 | OPENTDB_URL = os.getenv(
 32 |     "OPENTDB_URL", "https://opentdb.com/api.php"
 33 | ).strip()
 34 | 
 35 | DIFFICULTIES = ("easy", "medium", "hard")
 36 | DEFAULT_DIFFICULTY = "medium"
 37 | 
 38 | 
 39 | def normalize_difficulty(difficulty: str | None) -> str:
 40 |     """Приводит сложность к одному из допустимых значений."""
 41 |     value = (difficulty or "").strip().lower()
 42 |     return value if value in DIFFICULTIES else DEFAULT_DIFFICULTY
 43 | 
 44 | 
 45 | def generate_quiz(
 46 |     topic: str,
 47 |     difficulty: str,
 48 |     count: int,
 49 |     title: str | None = None,
 50 | ) -> dict:
 51 |     """Генерирует викторину и возвращает её описание.
 52 | 
 53 |     Возвращаемый словарь:
 54 |     ``{"topic", "difficulty", "title", "source", "questions"}``,
 55 |     где ``questions`` — список словарей
 56 |     ``{"question", "options", "correct", "explanation"}``.
 57 |     """
 58 |     topic = (topic or "Общие знания").strip()
 59 |     difficulty = normalize_difficulty(difficulty)
 60 |     count = max(1, min(20, int(count or 5)))
 61 |     title = (title or "").strip() or f"{topic} — {difficulty}"
 62 | 
 63 |     questions = _generate_with_deepseek(topic, difficulty, count)
 64 |     source = "deepseek"
 65 | 
 66 |     if not questions:
 67 |         questions = _generate_with_opentdb(topic, difficulty, count)
 68 |         source = "opentdb"
 69 | 
 70 |     return {
 71 |         "topic": topic,
 72 |         "difficulty": difficulty,
 73 |         "title": title,
 74 |         "weight": difficulty_to_weight(difficulty),
 75 |         "source": source,
 76 |         "questions": questions,
 77 |     }
 78 | 
 79 | 
 80 | # --- DeepSeek ----------------------------------------------------------------
 81 | 
 82 | def _chat_endpoint(base_url: str) -> str:
 83 |     """URL chat/completions для OpenAI-совместимого API."""
 84 |     return base_url.rstrip("/") + "/v1/chat/completions"
 85 | 
 86 | 
 87 | def _build_messages(topic: str, difficulty: str, count: int) -> list[dict]:
 88 |     """Формирует сообщения для чат-модели."""
 89 |     system = (
 90 |         "Ты генератор викторин. Отвечай строго валидным JSON без пояснений "
 91 |         "и без markdown-разметки."
 92 |     )
 93 |     user = (
 94 |         f"Сгенерируй викторину на тему «{topic}» сложности {difficulty}.\n"
 95 |         f"Ровно {count} вопросов. Верни JSON-массив объектов со полями:\n"
 96 |         '"question" — текст вопроса (строка),\n'
 97 |         '"options" — массив из 4 вариантов ответа (строки),\n'
 98 |         '"correct" — индекс правильного варианта (0..3),\n'
 99 |         '"explanation" — краткое пояснение правильного ответа (строка),\n'
100 |         f'"weight" — числовой вес сложности вопроса от {WEIGHT_MIN:g} '
101 |         f"до {WEIGHT_MAX:g} (1 — очень лёгкий, 5 — очень сложный), "
102 |         f"согласованный с общей сложностью {difficulty}.\n"
103 |         "Вопросы не должны повторяться."
104 |     )
105 |     return [
106 |         {"role": "system", "content": system},
107 |         {"role": "user", "content": user},
108 |     ]
109 | 
110 | 
111 | def _generate_with_deepseek(
112 |     topic: str, difficulty: str, count: int
113 | ) -> list[dict]:
114 |     """Запрос к DeepSeek. При любой ошибке возвращает пустой список."""
115 |     if not API_TOKEN:
116 |         return []
117 | 
118 |     payload = {
119 |         "model": AI_MODEL,
120 |         "messages": _build_messages(topic, difficulty, count),
121 |         "temperature": AI_TEMPERATURE,
122 |     }
123 |     headers = {
124 |         "Authorization": f"Bearer {API_TOKEN}",
125 |         "Content-Type": "application/json",
126 |     }
127 | 
128 |     try:
129 |         response = httpx.post(
130 |             _chat_endpoint(BASE_URL),
131 |             json=payload,
132 |             headers=headers,
133 |             timeout=AI_TIMEOUT,
134 |         )
135 |         response.raise_for_status()
136 |         data = response.json()
137 |         content = data["choices"][0]["message"]["content"]
138 |         return _parse_questions(content, count, difficulty)
139 |     except (httpx.HTTPError, KeyError, ValueError, TypeError):
140 |         return []
141 | 
142 | 
143 | def _parse_questions(text: str, count: int, difficulty: str) -> list[dict]:
144 |     """Извлекает JSON-массив вопросов из ответа модели."""
145 |     if not text:
146 |         return []
147 | 
148 |     cleaned = text.strip()
149 |     # Убираем markdown-обёртку ```json ... ```
150 |     cleaned = re.sub(r"^```(?:json)?", "", cleaned).strip()
151 |     cleaned = re.sub(r"```$", "", cleaned).strip()
152 | 
153 |     # Берём фрагмент от первой '[' до последней ']'.
154 |     start = cleaned.find("[")
155 |     end = cleaned.rfind("]")
156 |     if start == -1 or end == -1 or end < start:
157 |         return []
158 | 
159 |     try:
160 |         raw = json.loads(cleaned[start:end + 1])
161 |     except json.JSONDecodeError:
162 |         return []
163 | 
164 |     if not isinstance(raw, list):
165 |         return []
166 | 
167 |     return _normalize_questions(raw, count, difficulty)
168 | 
169 | 
170 | def _normalize_questions(
171 |     raw: list, count: int, difficulty: str
172 | ) -> list[dict]:
173 |     """Валидирует и нормализует список вопросов."""
174 |     fallback_weight = difficulty_to_weight(difficulty)
175 |     result: list[dict] = []
176 |     for item in raw:
177 |         if not isinstance(item, dict):
178 |             continue
179 |         question = str(item.get("question", "")).strip()
180 |         options = item.get("options")
181 |         if not question or not isinstance(options, list):
182 |             continue
183 |         options = [str(opt).strip() for opt in options if str(opt).strip()]
184 |         if len(options) < 2:
185 |             continue
186 |         try:
187 |             correct = int(item.get("correct", 0))
188 |         except (TypeError, ValueError):
189 |             correct = 0
190 |         if correct < 0 or correct >= len(options):
191 |             correct = 0
192 |         try:
193 |             weight = clamp_weight(
194 |                 float(item.get("weight", fallback_weight))
195 |             )
196 |         except (TypeError, ValueError):
197 |             weight = fallback_weight
198 |         result.append(
199 |             {
200 |                 "question": question,
201 |                 "options": options,
202 |                 "correct": correct,
203 |                 "explanation": str(item.get("explanation", "")).strip(),
204 |                 "weight": weight,
205 |             }
206 |         )
207 |         if len(result) >= count:
208 |             break
209 |     return result
210 | 
211 | 
212 | # --- OpenTDB (fallback) ------------------------------------------------------
213 | 
214 | def _generate_with_opentdb(
215 |     topic: str, difficulty: str, count: int
216 | ) -> list[dict]:
217 |     """Резервная генерация через OpenTDB. Ошибки гасятся в пустой список."""
218 |     params: dict[str, str | int] = {"amount": count, "type": "multiple"}
219 |     if difficulty in DIFFICULTIES:
220 |         params["difficulty"] = difficulty
221 | 
222 |     try:
223 |         response = httpx.get(
224 |             OPENTDB_URL, params=params, timeout=AI_TIMEOUT
225 |         )
226 |         response.raise_for_status()
227 |         data = response.json()
228 |     except (httpx.HTTPError, ValueError):
229 |         return []
230 | 
231 |     results = data.get("results")
232 |     if not isinstance(results, list):
233 |         return []
234 | 
235 |     questions: list[dict] = []
236 |     for item in results:
237 |         question = html.unescape(str(item.get("question", ""))).strip()
238 |         correct_answer = html.unescape(
239 |             str(item.get("correct_answer", ""))
240 |         ).strip()
241 |         incorrect = [
242 |             html.unescape(str(a)).strip()
243 |             for a in item.get("incorrect_answers", [])
244 |         ]
245 |         if not question or not correct_answer or not incorrect:
246 |             continue
247 | 
248 |         options = [correct_answer, *incorrect]
249 |         random.shuffle(options)
250 |         correct = options.index(correct_answer)
251 | 
252 |         item_difficulty = str(item.get("difficulty", "")).strip().lower()
253 |         weight = difficulty_to_weight(item_difficulty or difficulty)
254 | 
255 |         questions.append(
256 |             {
257 |                 "question": question,
258 |                 "options": options,
259 |                 "correct": correct,
260 |                 "explanation": f"Правильный ответ: {correct_answer}",
261 |                 "weight": weight,
262 |             }
263 |         )
264 |         if len(questions) >= count:
265 |             break
266 | 
267 |     return questions
268 | 
<environment_details>
# VSCode Visible Files
AGENTS.md

# VSCode Open Tabs
frontend/src/components/QuizPlayer.jsx,backend/_smoke_test2.py,AGENTS.md

# Actively Running Terminals
## Terminal 2 (Active)
### Working Directory: `c:/Dev/quiz-factory/backend`
### Original command: `python -m uvicorn main:app --host 127.0.0.1 --port 8000`
## Terminal 3 (Active)
### Working Directory: `c:\Dev\quiz-factory\frontend`
### Original command: `npm run dev`

# Current Time
Current time in ISO 8601 UTC format: 2026-12-15T18:33:50.104Z
User time zone: Europe/Moscow, UTC+3:00

# Current Mode
<slug>code</slug>
<name>💻 Code</name>
<model>default</model>
You have not created a todo list yet. Create one with `update_todo_list` if your task is complicated or involves multiple steps.
</environment_details>

---

**Assistant:**

[Reasoning]
Now let me read the frontend files and remaining: frontend/src/api.js, App.jsx, package.json, vite.config.js, seed_data.py, models/__init__.py, frontend/README.md. Let me read the key ones.
Now let me read the frontend files, models package init, and seed data to complete the picture.


[Tool Use: read_file]
Path: frontend/src/api.js
Mode: slice
Offset: 1
Limit: 300
Indentation: {
  "anchor_line": 1,
  "max_levels": 0,
  "max_lines": 0,
  "include_siblings": false,
  "include_header": false
}
[Tool Use: read_file]
Path: frontend/src/App.jsx
Mode: slice
Offset: 1
Limit: 400
Indentation: {
  "anchor_line": 1,
  "max_levels": 0,
  "max_lines": 0,
  "include_siblings": false,
  "include_header": false
}
[Tool Use: read_file]
Path: frontend/package.json
Mode: slice
Offset: 1
Limit: 200
Indentation: {
  "anchor_line": 1,
  "max_levels": 0,
  "max_lines": 0,
  "include_siblings": false,
  "include_header": false
}
[Tool Use: read_file]
Path: frontend/vite.config.js
Mode: slice
Offset: 1
Limit: 200
Indentation: {
  "anchor_line": 1,
  "max_levels": 0,
  "max_lines": 0,
  "include_siblings": false,
  "include_header": false
}
[Tool Use: read_file]
Path: backend/models/__init__.py
Mode: slice
Offset: 1
Limit: 200
Indentation: {
  "anchor_line": 1,
  "max_levels": 0,
  "max_lines": 0,
  "include_siblings": false,
  "include_header": false
}
[Tool Use: read_file]
Path: backend/seed_data.py
Mode: slice
Offset: 1
Limit: 100
Indentation: {
  "anchor_line": 1,
  "max_levels": 0,
  "max_lines": 0,
  "include_siblings": false,
  "include_header": false
}
[Tool Use: read_file]
Path: frontend/src/components/QuizSortFilter.jsx
Mode: slice
Offset: 1
Limit: 100
Indentation: {
  "anchor_line": 1,
  "max_levels": 0,
  "max_lines": 0,
  "include_siblings": false,
  "include_header": false
}

---

**User:**

[Tool]
File: frontend/src/api.js
 1 | // Клиент HTTP-API Quiz Factory.
 2 | // В dev-режиме запросы идут по относительному /api и проксируются Vite
 3 | // на backend (см. vite.config.js). В проде базовый адрес можно задать
 4 | // переменной окружения VITE_API_URL.
 5 | import axios from 'axios'
 6 | 
 7 | const api = axios.create({
 8 |   baseURL: import.meta.env.VITE_API_URL || '/api',
 9 |   timeout: 60000,
10 | })
11 | 
12 | /**
13 |  * Постраничный список викторин.
14 |  * @param {{ limit?: number, offset?: number, sort?: string }} params
15 |  *   sort: 'easy_to_hard' (по умолчанию) | 'hard_to_easy' | 'level_first'
16 |  * @returns {Promise<Array>}
17 |  */
18 | export async function fetchQuizzes({
19 |   limit = 20,
20 |   offset = 0,
21 |   sort = 'easy_to_hard',
22 | } = {}) {
23 |   const { data } = await api.get('/quizzes', {
24 |     params: { limit, offset, sort },
25 |   })
26 |   return data
27 | }
28 | 
29 | /**
30 |  * Викторина с вопросами (без правильных ответов).
31 |  * @param {number} id
32 |  * @returns {Promise<object>}
33 |  */
34 | export async function fetchQuiz(id) {
35 |   const { data } = await api.get(`/quizzes/${id}`)
36 |   return data
37 | }
38 | 
39 | /**
40 |  * Отправка ответов на проверку.
41 |  * @param {number} id
42 |  * @param {Array<{ question_id: number, selected: number }>} answers
43 |  * @returns {Promise<object>}
44 |  */
45 | export async function submitQuiz(id, answers) {
46 |   const { data } = await api.post(`/quizzes/${id}/submit`, { answers })
47 |   return data
48 | }
49 | 
50 | /**
51 |  * Текущий уровень пользователя и последние записи журнала адаптации.
52 |  * @returns {Promise<object>}
53 |  */
54 | export async function fetchLevel() {
55 |   const { data } = await api.get('/level')
56 |   return data
57 | }
58 | 
59 | /**
60 |  * Сброс уровня к 3 и очистка журнала адаптации.
61 |  * @returns {Promise<object>}
62 |  */
63 | export async function resetProgress() {
64 |   const { data } = await api.post('/reset')
65 |   return data
66 | }
67 | 
68 | export default api
69 | 
[Tool]
File: frontend/src/App.jsx
  1 | import { useCallback, useEffect, useRef, useState } from 'react'
  2 | import { fetchLevel, fetchQuizzes, resetProgress } from './api'
  3 | import LevelPanel from './components/LevelPanel'
  4 | import QuizCard from './components/QuizCard'
  5 | import QuizPlayer from './components/QuizPlayer'
  6 | import QuizSortFilter from './components/QuizSortFilter'
  7 | 
  8 | // Сколько викторин грузим за раз. Первая страница (самые популярные) — 20.
  9 | const PAGE_SIZE = 20
 10 | 
 11 | export default function App() {
 12 |   const [quizzes, setQuizzes] = useState([])
 13 |   const [offset, setOffset] = useState(0)
 14 |   const [hasMore, setHasMore] = useState(true)
 15 |   const [loading, setLoading] = useState(false)
 16 |   const [error, setError] = useState(null)
 17 | 
 18 |   const [levelInfo, setLevelInfo] = useState(null)
 19 |   const [resetting, setResetting] = useState(false)
 20 | 
 21 |   const [activeQuizId, setActiveQuizId] = useState(null)
 22 |   const [sort, setSort] = useState('easy_to_hard')
 23 | 
 24 |   const loadingRef = useRef(false)
 25 |   const sentinelRef = useRef(null)
 26 | 
 27 |   const loadLevel = useCallback(async () => {
 28 |     try {
 29 |       setLevelInfo(await fetchLevel())
 30 |     } catch {
 31 |       // Уровень не критичен для показа каталога — тихо игнорируем.
 32 |     }
 33 |   }, [])
 34 | 
 35 |   const loadPage = useCallback(
 36 |     async (startOffset, { replace = false } = {}) => {
 37 |       if (loadingRef.current) return
 38 |       loadingRef.current = true
 39 |       setLoading(true)
 40 |       setError(null)
 41 |       try {
 42 |         const page = await fetchQuizzes({
 43 |           limit: PAGE_SIZE,
 44 |           offset: startOffset,
 45 |           sort,
 46 |         })
 47 |         setQuizzes((prev) => (replace ? page : [...prev, ...page]))
 48 |         setOffset(startOffset + page.length)
 49 |         setHasMore(page.length === PAGE_SIZE)
 50 |       } catch {
 51 |         setError(
 52 |           'Не удалось загрузить викторины. Проверьте, что backend запущен.',
 53 |         )
 54 |         setHasMore(false)
 55 |       } finally {
 56 |         loadingRef.current = false
 57 |         setLoading(false)
 58 |       }
 59 |     },
 60 |     [sort],
 61 |   )
 62 | 
 63 |   const refreshCatalog = useCallback(async () => {
 64 |     setQuizzes([])
 65 |     setOffset(0)
 66 |     setHasMore(true)
 67 |     await Promise.all([loadLevel(), loadPage(0, { replace: true })])
 68 |   }, [loadLevel, loadPage])
 69 | 
 70 |   // Первичная загрузка каталога и уровня.
 71 |   useEffect(() => {
 72 |     refreshCatalog()
 73 |   }, [refreshCatalog])
 74 | 
 75 |   // Бесконечная прокрутка: догрузка при появлении «маячка» в зоне видимости.
 76 |   useEffect(() => {
 77 |     const node = sentinelRef.current
 78 |     if (!node || !hasMore || activeQuizId !== null) return undefined
 79 | 
 80 |     const observer = new IntersectionObserver(
 81 |       (entries) => {
 82 |         if (entries[0].isIntersecting && !loadingRef.current) {
 83 |           loadPage(offset)
 84 |         }
 85 |       },
 86 |       { rootMargin: '400px' },
 87 |     )
 88 |     observer.observe(node)
 89 |     return () => observer.disconnect()
 90 |   }, [offset, hasMore, activeQuizId, loadPage])
 91 | 
 92 |   const handleReset = async () => {
 93 |     setResetting(true)
 94 |     try {
 95 |       await resetProgress()
 96 |       await refreshCatalog()
 97 |     } catch {
 98 |       setError('Не удалось сбросить уровень')
 99 |     } finally {
100 |       setResetting(false)
101 |     }
102 |   }
103 | 
104 |   const handleExitQuiz = () => {
105 |     setActiveQuizId(null)
106 |     // Уровень мог измениться — пересобираем каталог с новой сортировкой.
107 |     refreshCatalog()
108 |   }
109 | 
110 |   return (
111 |     <div className="min-h-screen bg-slate-900 text-slate-100">
112 |       <header className="sticky top-0 z-30 border-b border-white/10 bg-slate-900/80 backdrop-blur">
113 |         <div className="mx-auto flex max-w-6xl flex-wrap items-center justify-between gap-3 px-4 py-3">
114 |           <div className="flex items-center gap-2">
115 |             <span className="text-xl font-bold tracking-tight text-white">
116 |               Quiz Factory
117 |             </span>
118 |             <span className="hidden rounded-full bg-indigo-500/15 px-2 py-0.5 text-xs font-medium text-indigo-300 ring-1 ring-indigo-500/30 sm:inline">
119 |               адаптивный каталог
120 |             </span>
121 |           </div>
122 |           <LevelPanel
123 |             levelInfo={levelInfo}
124 |             onReset={handleReset}
125 |             resetting={resetting}
126 |           />
127 |         </div>
128 |       </header>
129 | 
130 |       <main className="mx-auto max-w-6xl px-4 py-8">
131 |         {activeQuizId !== null ? (
132 |           <QuizPlayer
133 |             quizId={activeQuizId}
134 |             onExit={handleExitQuiz}
135 |             onFinished={loadLevel}
136 |           />
137 |         ) : (
138 |           <>
139 |             <section className="mb-6 flex flex-wrap items-end justify-between gap-3">
140 |               <div>
141 |                 <h1 className="text-2xl font-bold text-white">Викторины</h1>
142 |                 <p className="mt-1 text-sm text-slate-400">
143 |                   Выберите порядок отображения. Прокрутите вниз, чтобы
144 |                   загрузить ещё.
145 |                 </p>
146 |               </div>
147 |               <QuizSortFilter value={sort} onChange={setSort} />
148 |             </section>
149 | 
150 |             {error && (
151 |               <div className="mb-6 rounded-xl bg-rose-500/10 px-4 py-3 text-sm text-rose-300 ring-1 ring-rose-500/30">
152 |                 {error}
153 |               </div>
154 |             )}
155 | 
156 |             {quizzes.length === 0 && !loading ? (
157 |               <div className="rounded-2xl bg-slate-800/60 p-8 text-center ring-1 ring-white/10">
158 |                 <p className="text-slate-300">Пока нет викторин.</p>
159 |                 <p className="mt-1 text-sm text-slate-500">
160 |                   Залейте тестовые данные:{' '}
161 |                   <code className="rounded bg-slate-900 px-1.5 py-0.5">
162 |                     python seed_data.py
163 |                   </code>
164 |                 </p>
165 |               </div>
166 |             ) : (
167 |               <div className="grid grid-cols-1 gap-4 sm:grid-cols-2 lg:grid-cols-3">
168 |                 {quizzes.map((quiz) => (
169 |                   <QuizCard
170 |                     key={quiz.id}
171 |                     quiz={quiz}
172 |                     onStart={setActiveQuizId}
173 |                   />
174 |                 ))}
175 |               </div>
176 |             )}
177 | 
178 |             {hasMore && (
179 |               <div
180 |                 ref={sentinelRef}
181 |                 className="flex justify-center py-8 text-sm text-slate-500"
182 |               >
183 |                 {loading ? 'Загрузка…' : 'Прокрутите вниз…'}
184 |               </div>
185 |             )}
186 |             {!hasMore && quizzes.length > 0 && (
187 |               <p className="py-8 text-center text-sm text-slate-600">
188 |                 Это все викторины.
189 |               </p>
190 |             )}
191 |           </>
192 |         )}
193 |       </main>
194 |     </div>
195 |   )
196 | }
197 | 
[Tool]
File: frontend/package.json
 1 | {
 2 |   "name": "frontend",
 3 |   "private": true,
 4 |   "version": "0.0.0",
 5 |   "type": "module",
 6 |   "scripts": {
 7 |     "dev": "vite",
 8 |     "build": "vite build",
 9 |     "lint": "oxlint",
10 |     "preview": "vite preview"
11 |   },
12 |   "dependencies": {
13 |     "@tailwindcss/vite": "^4.3.5",
14 |     "axios": "^1.22.0",
15 |     "react": "^19.3.1",
16 |     "react-dom": "^19.3.1"
17 |   },
18 |   "devDependencies": {
19 |     "@types/react": "^19.3.3",
20 |     "@types/react-dom": "^19.3.0",
21 |     "@vitejs/plugin-react": "^6.3.1",
22 |     "autoprefixer": "^10.7.1",
23 |     "oxlint": "^1.97.0",
24 |     "postcss": "^8.5.35",
25 |     "tailwindcss": "^4.3.5",
26 |     "vite": "^8.4.3"
27 |   }
28 | }
29 | 
[Tool]
File: frontend/vite.config.js
 1 | import { defineConfig } from 'vite'
 2 | import react from '@vitejs/plugin-react'
 3 | import tailwindcss from '@tailwindcss/vite'
 4 | 
 5 | // Backend FastAPI по умолчанию слушает 127.0.0.1:8000.
 6 | // Прокси избавляет от CORS в dev и позволяет звать API по относительному /api.
 7 | const API_TARGET = process.env.VITE_API_TARGET || 'http://127.0.0.1:8000'
 8 | 
 9 | export default defineConfig({
10 |   plugins: [react(), tailwindcss()],
11 |   server: {
12 |     proxy: {
13 |       '/api': {
14 |         target: API_TARGET,
15 |         changeOrigin: true,
16 |       },
17 |     },
18 |   },
19 | })
[Tool]
File: backend/models/__init__.py
 1 | """Слой доступа к данным Quiz Factory.
 2 | 
 3 | Пакет собран из подмодулей: базовое подключение и схема (``db``), работа с
 4 | уровнем пользователя (``level``) и викторинами (``quizzes``). Публичные имена
 5 | реэкспортируются здесь, поэтому прежний импорт ``import models`` продолжает
 6 | работать без изменений.
 7 | """
 8 | 
 9 | from .db import (
10 |     DB_PATH,
11 |     DEFAULT_LEVEL,
12 |     DEFAULT_USER_ID,
13 |     DEFAULT_WEIGHT,
14 |     DIFFICULTY_WEIGHTS,
15 |     MAX_LEVEL,
16 |     MIN_LEVEL,
17 |     WEIGHT_MAX,
18 |     WEIGHT_MIN,
19 |     WEIGHT_STEP,
20 |     clamp_weight,
21 |     difficulty_to_weight,
22 |     get_connection,
23 |     init_db,
24 |     weight_to_difficulty,
25 | )
26 | from .level import (
27 |     get_adaptation_log,
28 |     get_level,
29 |     level_to_difficulty,
30 |     log_adaptation,
31 |     reset,
32 |     set_level,
33 | )
34 | from .quizzes import (
35 |     create_quiz,
36 |     get_quiz,
37 |     get_questions,
38 |     get_quizzes,
39 |     get_weight_log,
40 |     save_result,
41 |     update_quiz_weight,
42 | )
43 | 
44 | __all__ = [
45 |     "DB_PATH",
46 |     "DEFAULT_LEVEL",
47 |     "DEFAULT_USER_ID",
48 |     "DEFAULT_WEIGHT",
49 |     "DIFFICULTY_WEIGHTS",
50 |     "MAX_LEVEL",
51 |     "MIN_LEVEL",
52 |     "WEIGHT_MAX",
53 |     "WEIGHT_MIN",
54 |     "WEIGHT_STEP",
55 |     "clamp_weight",
56 |     "difficulty_to_weight",
57 |     "get_connection",
58 |     "init_db",
59 |     "weight_to_difficulty",
60 |     "get_adaptation_log",
61 |     "get_level",
62 |     "level_to_difficulty",
63 |     "log_adaptation",
64 |     "reset",
65 |     "set_level",
66 |     "create_quiz",
67 |     "get_quiz",
68 |     "get_questions",
69 |     "get_quizzes",
70 |     "get_weight_log",
71 |     "save_result",
72 |     "update_quiz_weight",
73 | ]
74 | 
[Tool]
File: backend/seed_data.py
IMPORTANT: File content truncated.
	Status: Showing lines 1-100 of 694 total lines.
	To read more: Use the read_file tool with offset=101 and limit=100.
	
	  1 | """Тестовые данные для MVP Quiz Factory.
  2 | 
  3 | Скрипт заполняет базу данных 9 викторинами (3 популярные темы × 3 уровня
  4 | сложности) и выгружает те же данные в отдельный JSON-файл.
  5 | 
  6 | Запуск из папки backend/:
  7 |     python seed_data.py            # добавить отсутствующие викторины
  8 |     python seed_data.py --reset    # очистить викторины и залить заново
  9 | """
 10 | 
 11 | import argparse
 12 | import json
 13 | from pathlib import Path
 14 | 
 15 | import models
 16 | 
 17 | _BASE_DIR = Path(__file__).resolve().parent
 18 | JSON_PATH = _BASE_DIR / "seed_data.json"
 19 | 
 20 | 
 21 | # --- Данные ------------------------------------------------------------------
 22 | # Три популярные темы: Космос, История России, Программирование.
 23 | # По каждой теме — три викторины разной сложности (easy / medium / hard).
 24 | 
 25 | SEED_QUIZZES: list[dict] = [
 26 |     # === Космос =============================================================
 27 |     {
 28 |         "topic": "Космос",
 29 |         "difficulty": "easy",
 30 |         "title": "Космос для начинающих",
 31 |         "questions": [
 32 |             {
 33 |                 "question": "Какая планета Солнечной системы самая большая?",
 34 |                 "options": ["Сатурн", "Юпитер", "Нептун", "Земля"],
 35 |                 "correct": 1,
 36 |                 "explanation": (
 37 |                     "Юпитер — крупнейшая планета Солнечной системы."
 38 |                 ),
 39 |             },
 40 |             {
 41 |                 "question": "Сколько планет в Солнечной системе?",
 42 |                 "options": ["8", "9", "7", "10"],
 43 |                 "correct": 0,
 44 |                 "explanation": "С 2006 года официально 8 планет.",
 45 |             },
 46 |             {
 47 |                 "question": "Как называется естественный спутник Земли?",
 48 |                 "options": ["Титан", "Фобос", "Луна", "Европа"],
 49 |                 "correct": 2,
 50 |                 "explanation": (
 51 |                     "Луна — единственный естественный спутник Земли."
 52 |                 ),
 53 |             },
 54 |             {
 55 |                 "question": "Какая звезда ближайшая к Земле?",
 56 |                 "options": [
 57 |                     "Сириус",
 58 |                     "Полярная",
 59 |                     "Проксима Центавра",
 60 |                     "Солнце",
 61 |                 ],
 62 |                 "correct": 3,
 63 |                 "explanation": "Солнце — ближайшая к Земле звезда.",
 64 |             },
 65 |             {
 66 |                 "question": "Какую планету называют «красной планетой»?",
 67 |                 "options": ["Венера", "Марс", "Меркурий", "Юпитер"],
 68 |                 "correct": 1,
 69 |                 "explanation": (
 70 |                     "Марс имеет красноватый цвет из-за оксида железа."
 71 |                 ),
 72 |             },
 73 |         ],
 74 |     },
 75 |     {
 76 |         "topic": "Космос",
 77 |         "difficulty": "medium",
 78 |         "title": "Космос: средний уровень",
 79 |         "questions": [
 80 |             {
 81 |                 "question": "Кто первым вышел в открытый космос?",
 82 |                 "options": [
 83 |                     "Юрий Гагарин",
 84 |                     "Алексей Леонов",
 85 |                     "Нил Армстронг",
 86 |                     "Базз Олдрин",
 87 |                 ],
 88 |                 "correct": 1,
 89 |                 "explanation": "Алексей Леонов — 18 марта 1965 года.",
 90 |             },
 91 |             {
 92 |                 "question": "Как называется наша галактика?",
 93 |                 "options": [
 94 |                     "Андромеда",
 95 |                     "Треугольник",
 96 |                     "Млечный Путь",
 97 |                     "Большое Магелланово Облако",
 98 |                 ],
 99 |                 "correct": 2,
100 |                 "explanation": "Наша галактика — Млечный Путь.",
[Tool]
File: frontend/src/components/QuizSortFilter.jsx
 1 | // Переключатель порядка отображения викторин в каталоге.
 2 | const OPTIONS = [
 3 |   { value: 'easy_to_hard', label: 'Вес ↑ (лёгкие → сложные)' },
 4 |   { value: 'hard_to_easy', label: 'Вес ↓ (сложные → лёгкие)' },
 5 |   { value: 'level_first', label: 'Под мой уровень' },
 6 | ]
 7 | 
 8 | /**
 9 |  * Фильтр сортировки каталога.
10 |  * @param {{ value: string, onChange: (value: string) => void }} props
11 |  */
12 | export default function QuizSortFilter({ value, onChange }) {
13 |   return (
14 |     <div
15 |       role="group"
16 |       aria-label="Сортировка викторин"
17 |       className="inline-flex flex-wrap gap-1 rounded-lg bg-slate-800/60 p-1 ring-1 ring-white/10"
18 |     >
19 |       {OPTIONS.map((option) => {
20 |         const active = value === option.value
21 |         return (
22 |           <button
23 |             key={option.value}
24 |             type="button"
25 |             onClick={() => onChange(option.value)}
26 |             aria-pressed={active}
27 |             className={`rounded-md px-3 py-1.5 text-sm font-medium transition ${
28 |               active
29 |                 ? 'bg-indigo-600 text-white'
30 |                 : 'text-slate-300 hover:bg-slate-700/60 hover:text-white'
31 |             }`}
32 |           >
33 |             {option.label}
34 |           </button>
35 |         )
36 |       })}
37 |     </div>
38 |   )
39 | }
40 | 
<environment_details>
# VSCode Visible Files
AGENTS.md

# VSCode Open Tabs
frontend/src/components/QuizPlayer.jsx,backend/_smoke_test2.py,AGENTS.md

# Actively Running Terminals
## Terminal 2 (Active)
### Working Directory: `c:/Dev/quiz-factory/backend`
### Original command: `python -m uvicorn main:app --host 127.0.0.1 --port 8000`
## Terminal 3 (Active)
### Working Directory: `c:\Dev\quiz-factory\frontend`
### Original command: `npm run dev`

# Current Time
Current time in ISO 8601 UTC format: 2026-12-15T18:33:55.722Z
User time zone: Europe/Moscow, UTC+3:00

# Current Mode
<slug>code</slug>
<name>💻 Code</name>
<model>default</model>
You have not created a todo list yet. Create one with `update_todo_list` if your task is complicated or involves multiple steps.
</environment_details>

---

**Assistant:**

[Reasoning]
Now I have a comprehensive understanding. Let me also check the QuizPlayer.jsx and LevelPanel.jsx briefly to describe UI, and the seed_data.py args. But I think I have enough. Let me quickly read LevelPanel and QuizPlayer for accuracy about UI behavior.

Actually, I have enough to write a thorough README. Let me check QuizPlayer briefly for the level/weight feedback shown.

Let me read the components quickly.
I have enough understanding of the backend. Let me quickly check the two remaining UI components to describe behavior accurately.


[Tool Use: read_file]
Path: frontend/src/components/LevelPanel.jsx
Mode: slice
Offset: 1
Limit: 200
Indentation: {
  "anchor_line": 1,
  "max_levels": 0,
  "max_lines": 0,
  "include_siblings": false,
  "include_header": false
}
[Tool Use: read_file]
Path: frontend/src/components/QuizPlayer.jsx
Mode: slice
Offset: 1
Limit: 300
Indentation: {
  "anchor_line": 1,
  "max_levels": 0,
  "max_lines": 0,
  "include_siblings": false,
  "include_header": false
}
[Tool Use: read_file]
Path: frontend/src/components/QuizCard.jsx
Mode: slice
Offset: 1
Limit: 200
Indentation: {
  "anchor_line": 1,
  "max_levels": 0,
  "max_lines": 0,
  "include_siblings": false,
  "include_header": false
}

---

**User:**

[Tool]
File: frontend/src/components/LevelPanel.jsx
 1 | import { useEffect, useRef, useState } from 'react'
 2 | import { difficultyMeta, formatDate } from '../utils'
 3 | 
 4 | /**
 5 |  * Панель уровня пользователя: текущий уровень, журнал адаптации и сброс.
 6 |  * @param {{ levelInfo: object|null, onReset: () => void, resetting: boolean }} props
 7 |  */
 8 | export default function LevelPanel({ levelInfo, onReset, resetting }) {
 9 |   const [open, setOpen] = useState(false)
10 |   const wrapperRef = useRef(null)
11 | 
12 |   // Закрываем выпадающий журнал по клику вне панели.
13 |   useEffect(() => {
14 |     if (!open) return undefined
15 |     const handleClick = (event) => {
16 |       if (wrapperRef.current && !wrapperRef.current.contains(event.target)) {
17 |         setOpen(false)
18 |       }
19 |     }
20 |     document.addEventListener('mousedown', handleClick)
21 |     return () => document.removeEventListener('mousedown', handleClick)
22 |   }, [open])
23 | 
24 |   const level = levelInfo?.level ?? 3
25 |   const meta = difficultyMeta(levelInfo?.difficulty)
26 |   const log = levelInfo?.log ?? []
27 | 
28 |   return (
29 |     <div ref={wrapperRef} className="relative flex items-center gap-2">
30 |       <div className="flex items-center gap-2 rounded-xl bg-slate-800/60 px-3 py-2 ring-1 ring-white/10">
31 |         <span className="text-xs uppercase tracking-wide text-slate-400">
32 |           Уровень
33 |         </span>
34 |         <span className="text-lg font-bold text-white">{level}</span>
35 |         <span className={`rounded-full px-2 py-0.5 text-xs ring-1 ${meta.badge}`}>
36 |           {meta.label}
37 |         </span>
38 |       </div>
39 | 
40 |       <button
41 |         type="button"
42 |         onClick={() => setOpen((value) => !value)}
43 |         className="rounded-xl bg-slate-800/60 px-3 py-2 text-sm font-medium text-slate-200 ring-1 ring-white/10 transition hover:bg-slate-700/60"
44 |       >
45 |         Журнал
46 |       </button>
47 | 
48 |       <button
49 |         type="button"
50 |         onClick={onReset}
51 |         disabled={resetting}
52 |         className="rounded-xl bg-slate-800/60 px-3 py-2 text-sm font-medium text-slate-200 ring-1 ring-white/10 transition hover:bg-slate-700/60 disabled:cursor-not-allowed disabled:opacity-50"
53 |       >
54 |         {resetting ? 'Сброс…' : 'Сброс'}
55 |       </button>
56 | 
57 |       {open && (
58 |         <div className="absolute right-0 top-full z-40 mt-2 w-80 rounded-xl bg-slate-800 p-4 text-sm shadow-2xl ring-1 ring-white/10">
59 |           <p className="mb-2 font-semibold text-white">Журнал адаптации</p>
60 |           {log.length === 0 ? (
61 |             <p className="text-slate-400">
62 |               Пока пусто — пройдите викторину, и уровень изменится.
63 |             </p>
64 |           ) : (
65 |             <ul className="space-y-2">
66 |               {log.map((entry) => (
67 |                 <li key={entry.id} className="rounded-lg bg-slate-900/60 p-2">
68 |                   <div className="flex items-center justify-between text-slate-200">
69 |                     <span>
70 |                       Уровень {entry.old_level} → {entry.new_level}
71 |                     </span>
72 |                     <span className="text-xs text-slate-500">
73 |                       {formatDate(entry.created_at)}
74 |                     </span>
75 |                   </div>
76 |                   <div className="text-xs text-slate-400">{entry.reason}</div>
77 |                 </li>
78 |               ))}
79 |             </ul>
80 |           )}
81 |         </div>
82 |       )}
83 |     </div>
84 |   )
85 | }
86 | 
[Tool]
File: frontend/src/components/QuizPlayer.jsx
IMPORTANT: File content truncated.
	Status: Showing lines 1-300 of 378 total lines.
	To read more: Use the read_file tool with offset=301 and limit=300.
	
	  1 | import { useEffect, useState } from 'react'
  2 | import { fetchQuiz, submitQuiz } from '../api'
  3 | import { formatWeight } from '../utils'
  4 | 
  5 | /** Экран результата после завершения викторины. */
  6 | function ResultView({ result, quiz, onRestart, onExit }) {
  7 |   const improved = result.new_level > result.old_level
  8 |   const dropped = result.new_level < result.old_level
  9 |   const levelColor = improved
 10 |     ? 'text-emerald-400'
 11 |     : dropped
 12 |       ? 'text-rose-400'
 13 |       : 'text-slate-200'
 14 | 
 15 |   // Рост веса = викторина стала сложнее, падение = проще.
 16 |   const weightUp = result.new_weight > result.old_weight
 17 |   const weightDown = result.new_weight < result.old_weight
 18 |   const weightColor = weightUp
 19 |     ? 'text-rose-400'
 20 |     : weightDown
 21 |       ? 'text-emerald-400'
 22 |       : 'text-slate-200'
 23 | 
 24 |   const review = result.review ?? []
 25 |   const incorrect = review.filter((item) => !item.is_correct)
 26 | 
 27 |   return (
 28 |     <div className="mx-auto max-w-xl text-center">
 29 |       <h2 className="text-xl font-semibold text-white">{quiz.title}</h2>
 30 |       <p className="mt-1 text-sm text-slate-400">Викторина пройдена</p>
 31 | 
 32 |       <div className="mt-6 rounded-2xl bg-slate-800/60 p-8 ring-1 ring-white/10">
 33 |         <div className="text-5xl font-bold text-white">{result.percent}%</div>
 34 |         <p className="mt-2 text-slate-300">
 35 |           Правильно {result.correct} из {result.total}
 36 |         </p>
 37 | 
 38 |         <div className="mt-6 flex items-center justify-center gap-3 text-lg">
 39 |           <span className="text-slate-400">{result.old_level}</span>
 40 |           <span className="text-slate-500" aria-hidden="true">
 41 |             →
 42 |           </span>
 43 |           <span className={`font-bold ${levelColor}`}>{result.new_level}</span>
 44 |         </div>
 45 |         <p className={`mt-1 text-sm ${levelColor}`}>{result.changes}</p>
 46 |         <p className="mt-1 text-xs text-slate-500">
 47 |           correct_rate = {Math.round(result.correct_rate * 100)}%
 48 |         </p>
 49 | 
 50 |         <div className="mt-5 border-t border-white/10 pt-4">
 51 |           <p className="text-xs uppercase tracking-wide text-slate-500">
 52 |             Вес сложности викторины
 53 |           </p>
 54 |           <div className="mt-1 flex items-center justify-center gap-3 text-lg">
 55 |             <span className="text-slate-400">
 56 |               {formatWeight(result.old_weight)}
 57 |             </span>
 58 |             <span className="text-slate-500" aria-hidden="true">
 59 |               →
 60 |             </span>
 61 |             <span className={`font-bold ${weightColor}`}>
 62 |               {formatWeight(result.new_weight)}
 63 |             </span>
 64 |           </div>
 65 |           <p className={`mt-1 text-sm ${weightColor}`}>
 66 |             {result.weight_changes}
 67 |           </p>
 68 |         </div>
 69 |       </div>
 70 | 
 71 |       {incorrect.length > 0 && (
 72 |         <div className="mt-6 text-left">
 73 |           <h3 className="mb-3 text-sm font-semibold uppercase tracking-wide text-slate-400">
 74 |             Разбор ошибок ({incorrect.length})
 75 |           </h3>
 76 |           <div className="space-y-3">
 77 |             {incorrect.map((item, itemIndex) => (
 78 |               <div
 79 |                 key={item.question_id}
 80 |                 className="rounded-2xl bg-slate-800/60 p-5 ring-1 ring-white/10"
 81 |               >
 82 |                 <p className="font-medium text-white">
 83 |                   {itemIndex + 1}. {item.question}
 84 |                 </p>
 85 | 
 86 |                 <div className="mt-3 space-y-2 text-sm">
 87 |                   {item.options.map((option, optionIndex) => {
 88 |                     const isCorrectOption = optionIndex === item.correct
 89 |                     const isSelectedOption = optionIndex === item.selected
 90 |                     const optionClass = isCorrectOption
 91 |                       ? 'bg-emerald-600/20 text-emerald-200 ring-emerald-500/60'
 92 |                       : isSelectedOption
 93 |                         ? 'bg-rose-600/20 text-rose-200 ring-rose-500/60'
 94 |                         : 'bg-slate-900/40 text-slate-300 ring-white/10'
 95 |                     return (
 96 |                       <div
 97 |                         key={optionIndex}
 98 |                         className={`flex items-center gap-2 rounded-lg px-3 py-2 ring-1 ${optionClass}`}
 99 |                       >
100 |                         <span className="font-semibold">
101 |                           {String.fromCharCode(65 + optionIndex)}.
102 |                         </span>
103 |                         <span>{option}</span>
104 |                         {isSelectedOption && (
105 |                           <span className="ml-auto shrink-0 text-xs">
106 |                             ваш ответ
107 |                           </span>
108 |                         )}
109 |                         {isCorrectOption && (
110 |                           <span className="ml-auto shrink-0 text-xs">
111 |                             верный ответ
112 |                           </span>
113 |                         )}
114 |                       </div>
115 |                     )
116 |                   })}
117 |                 </div>
118 | 
119 |                 {item.selected < 0 && (
120 |                   <p className="mt-2 text-xs text-slate-500">
121 |                     Ответ не был дан
122 |                   </p>
123 |                 )}
124 | 
125 |                 {item.explanation && (
126 |                   <p className="mt-3 text-sm text-slate-300">
127 |                     <span className="font-semibold text-indigo-300">
128 |                       Пояснение:{' '}
129 |                     </span>
130 |                     {item.explanation}
131 |                   </p>
132 |                 )}
133 |               </div>
134 |             ))}
135 |           </div>
136 |         </div>
137 |       )}
138 | 
139 |       <div className="mt-6 flex items-center justify-center gap-3">
140 |         <button
141 |           type="button"
142 |           onClick={onRestart}
143 |           className="rounded-lg bg-slate-800/60 px-4 py-2 font-medium text-slate-200 ring-1 ring-white/10 transition hover:bg-slate-700/60"
144 |         >
145 |           Пройти заново
146 |         </button>
147 |         <button
148 |           type="button"
149 |           onClick={onExit}
150 |           className="rounded-lg bg-indigo-600 px-5 py-2 font-semibold text-white transition hover:bg-indigo-500"
151 |         >
152 |           К списку
153 |         </button>
154 |       </div>
155 |     </div>
156 |   )
157 | }
158 | 
159 | /**
160 |  * Прохождение викторины: загрузка вопросов, ответы, отправка, результат.
161 |  * @param {{ quizId: number, onExit: () => void, onFinished?: () => void }} props
162 |  */
163 | export default function QuizPlayer({ quizId, onExit, onFinished }) {
164 |   const [quiz, setQuiz] = useState(null)
165 |   const [loading, setLoading] = useState(true)
166 |   const [error, setError] = useState(null)
167 |   const [index, setIndex] = useState(0)
168 |   const [answers, setAnswers] = useState({})
169 |   const [submitting, setSubmitting] = useState(false)
170 |   const [result, setResult] = useState(null)
171 | 
172 |   // Загрузка викторины при смене id.
173 |   useEffect(() => {
174 |     let alive = true
175 |     setLoading(true)
176 |     setError(null)
177 |     setQuiz(null)
178 |     setResult(null)
179 |     setIndex(0)
180 |     setAnswers({})
181 | 
182 |     fetchQuiz(quizId)
183 |       .then((data) => {
184 |         if (alive) setQuiz(data)
185 |       })
186 |       .catch(() => {
187 |         if (alive) setError('Не удалось загрузить викторину')
188 |       })
189 |       .finally(() => {
190 |         if (alive) setLoading(false)
191 |       })
192 | 
193 |     return () => {
194 |       alive = false
195 |     }
196 |   }, [quizId])
197 | 
198 |   const questions = quiz?.questions ?? []
199 |   const total = questions.length
200 |   const current = questions[index]
201 |   const answeredCount = Object.keys(answers).length
202 | 
203 |   const restart = () => {
204 |     setIndex(0)
205 |     setAnswers({})
206 |     setResult(null)
207 |     setError(null)
208 |   }
209 | 
210 |   const choose = (questionId, optionIndex) => {
211 |     setAnswers((prev) => ({ ...prev, [questionId]: optionIndex }))
212 |   }
213 | 
214 |   const handleSubmit = async () => {
215 |     setSubmitting(true)
216 |     setError(null)
217 |     try {
218 |       const payload = questions.map((question) => ({
219 |         question_id: question.id,
220 |         selected: answers[question.id] ?? -1,
221 |       }))
222 |       const data = await submitQuiz(quizId, payload)
223 |       setResult(data)
224 |       if (onFinished) onFinished()
225 |     } catch {
226 |       setError('Не удалось отправить ответы. Попробуйте ещё раз.')
227 |     } finally {
228 |       setSubmitting(false)
229 |     }
230 |   }
231 | 
232 |   if (loading) {
233 |     return (
234 |       <div className="flex min-h-[40vh] items-center justify-center text-slate-400">
235 |         Загрузка викторины…
236 |       </div>
237 |     )
238 |   }
239 | 
240 |   if (error && !quiz) {
241 |     return (
242 |       <div className="mx-auto max-w-md rounded-2xl bg-slate-800/60 p-6 text-center ring-1 ring-white/10">
243 |         <p className="text-rose-300">{error}</p>
244 |         <button
245 |           type="button"
246 |           onClick={onExit}
247 |           className="mt-4 rounded-lg bg-indigo-600 px-4 py-2 font-semibold text-white transition hover:bg-indigo-500"
248 |         >
249 |           К списку
250 |         </button>
251 |       </div>
252 |     )
253 |   }
254 | 
255 |   if (result) {
256 |     return (
257 |       <ResultView
258 |         result={result}
259 |         quiz={quiz}
260 |         onRestart={restart}
261 |         onExit={onExit}
262 |       />
263 |     )
264 |   }
265 | 
266 |   if (!current) {
267 |     return (
268 |       <div className="mx-auto max-w-md rounded-2xl bg-slate-800/60 p-6 text-center text-slate-300 ring-1 ring-white/10">
269 |         <p>В этой викторине нет вопросов.</p>
270 |         <button
271 |           type="button"
272 |           onClick={onExit}
273 |           className="mt-4 rounded-lg bg-indigo-600 px-4 py-2 font-semibold text-white transition hover:bg-indigo-500"
274 |         >
275 |           К списку
276 |         </button>
277 |       </div>
278 |     )
279 |   }
280 | 
281 |   const selected = answers[current.id]
282 |   const isLast = index === total - 1
283 |   const progress = Math.round(((index + 1) / total) * 100)
284 | 
285 |   return (
286 |     <div className="mx-auto max-w-2xl">
287 |       <div className="mb-4 flex items-center justify-between gap-4">
288 |         <button
289 |           type="button"
290 |           onClick={onExit}
291 |           className="text-sm text-slate-400 transition hover:text-slate-200"
292 |         >
293 |           ← К списку
294 |         </button>
295 |         <span className="text-sm text-slate-400">
296 |           Вопрос {index + 1} из {total}
297 |         </span>
298 |       </div>
299 | 
300 |       <h2 className="text-xl font-semibold text-white">{quiz.title}</h2>
[Tool]
File: frontend/src/components/QuizCard.jsx
 1 | import { difficultyMeta, formatWeight, pluralRu } from '../utils'
 2 | 
 3 | /**
 4 |  * Карточка викторины в каталоге.
 5 |  * @param {{ quiz: object, onStart: (id: number) => void }} props
 6 |  */
 7 | export default function QuizCard({ quiz, onStart }) {
 8 |   const meta = difficultyMeta(quiz.difficulty)
 9 | 
10 |   return (
11 |     <article className="group flex flex-col rounded-2xl bg-slate-800/60 p-5 ring-1 ring-white/10 transition hover:bg-slate-800 hover:ring-indigo-500/50">
12 |       <div className="flex flex-wrap items-center gap-2">
13 |         <span
14 |           className={`inline-flex items-center rounded-full px-2.5 py-0.5 text-xs font-medium ring-1 ${meta.badge}`}
15 |         >
16 |           {meta.label}
17 |         </span>
18 |         <span className="inline-flex items-center rounded-full bg-slate-500/15 px-2.5 py-0.5 text-xs font-medium text-slate-300 ring-1 ring-slate-500/30">
19 |           Вес {formatWeight(quiz.weight)}
20 |         </span>
21 |         {quiz.recommended && (
22 |           <span className="inline-flex items-center rounded-full bg-indigo-500/15 px-2.5 py-0.5 text-xs font-medium text-indigo-300 ring-1 ring-indigo-500/30">
23 |             Рекомендуем
24 |           </span>
25 |         )}
26 |       </div>
27 | 
28 |       <h3 className="mt-3 text-lg font-semibold leading-snug text-white">
29 |         {quiz.title}
30 |       </h3>
31 |       <p className="mt-1 text-sm text-slate-400">{quiz.topic}</p>
32 | 
33 |       <div className="mt-4 flex items-center gap-2 text-xs text-slate-500">
34 |         <span>
35 |           {quiz.question_count}{' '}
36 |           {pluralRu(quiz.question_count, ['вопрос', 'вопроса', 'вопросов'])}
37 |         </span>
38 |         <span aria-hidden="true">•</span>
39 |         <span>
40 |           {quiz.plays}{' '}
41 |           {pluralRu(quiz.plays, [
42 |             'прохождение',
43 |             'прохождения',
44 |             'прохождений',
45 |           ])}
46 |         </span>
47 |       </div>
48 | 
49 |       <button
50 |         type="button"
51 |         onClick={() => onStart(quiz.id)}
52 |         className="mt-5 w-full rounded-lg bg-indigo-600 py-2.5 font-semibold text-white transition hover:bg-indigo-500 focus:outline-none focus-visible:ring-2 focus-visible:ring-indigo-400"
53 |       >
54 |         Пройти
55 |       </button>
56 |     </article>
57 |   )
58 | }
59 | 
<environment_details>
# VSCode Visible Files
AGENTS.md

# VSCode Open Tabs
frontend/src/components/QuizPlayer.jsx,backend/_smoke_test2.py,AGENTS.md

# Actively Running Terminals
## Terminal 2 (Active)
### Working Directory: `c:/Dev/quiz-factory/backend`
### Original command: `python -m uvicorn main:app --host 127.0.0.1 --port 8000`
## Terminal 3 (Active)
### Working Directory: `c:\Dev\quiz-factory\frontend`
### Original command: `npm run dev`

# Current Time
Current time in ISO 8601 UTC format: 2026-12-15T18:34:02.728Z
User time zone: Europe/Moscow, UTC+3:00

# Current Mode
<slug>code</slug>
<name>💻 Code</name>
<model>default</model>
You have not created a todo list yet. Create one with `update_todo_list` if your task is complicated or involves multiple steps.
</environment_details>

---

**Assistant:**

[Reasoning]
Now I have a full picture. Let me write the README.md. I'll write it in Russian, detailed about the weight system (user level and quiz weight), local setup guide, and mention AI key availability.

Let me structure:

1. О проекте
2. Стек и структура
3. Как работает адаптация (подробно)
   - Два независимых механизма: уровень пользователя (персональный) и вес викторины (глобальный)
   - Веса: шкала 1..5, соответствие difficulty, шаг 0.5, границы
   - Уровень пользователя: старт 3, диапазон 1..5, правила correct_rate
   - Влияние: сортировка, recommended, tolerance
   - Таблицы
4. Локальный запуск
   - Backend
   - Frontend
   - Проверка
5. AI-генерация (админ) - с ключом
6. API эндпоинты
7. Пример сценария адаптации

Let me write it. Keep it accurate.

Note about .env: need to create .env from .env.example. DB already populated (quiz.db included).

Let me write README.md.

I need to be careful about the "recommended" logic: RECOMMEND_TOLERANCE = 1.0, target_weight = level.

Sorting: default easy_to_hard. level_first sorts recommended first then by closeness.

Weight change: rate > 0.8 → weight - 0.5; rate < 0.5 → weight + 0.5; else unchanged. Global (all users).

Level change: rate > 0.8 → +1; rate < 0.5 → -1; else unchanged. Clamped 1..5.

Important nuance: weight > 0.8 decreases weight (quiz was easier than thought). Level increases. Interesting.

difficulty label sync: weight_to_difficulty: < 2.5 easy, < 4.0 medium, else hard.

Let me write.

I'll write the full README now.
I now have a complete picture of the project. I'll write the README.


[Tool Use: write_to_file]
Path: README.md
Content: # Quiz Factory

Адаптивный каталог викторин: пользователь видит список викторин, проходит их,
а система **на ходу подстраивает и уровень пользователя, и сложность самих
викторин** — так, чтобы каталог постепенно подстраивался под реальный уровень
игры. Проект демонстрирует адаптацию поведения под данные без единой строчки
ручной настройки.

- **Backend:** FastAPI + SQLite (стандартный `sqlite3`, без ORM)
- **Frontend:** React (Vite) + Tailwind CSS v4 + axios
- **AI-генерация:** DeepSeek (через proxyapi.ru) с fallback на OpenTDB

Роли упрощены под тестовое задание:

- **Пользователь** — один, `user_id = 1`, без логина.
- **Админ** — доступ к генерации викторин через флаг `ADMIN_MODE=true`, без
  аутентификации.

---

## Содержание

- [Быстрый старт](#быстрый-старт)
- [Как устроена адаптация](#как-устроена-адаптация)
  - [Два независимых веса](#два-независимых-веса)
  - [Шкала весов](#шкала-весов)
  - [Уровень пользователя](#уровень-пользователя-персональная-адаптация)
  - [Вес викторины](#вес-викторины-глобальная-адаптация)
  - [Как это меняет каталог](#как-это-меняет-каталог)
  - [Полный пример](#полный-пример-одного-прохождения)
- [Структура проекта](#структура-проекта)
- [Переменные окружения](#переменные-окружения)
- [API](#api)
- [Схема БД](#схема-бд)
- [AI-генерация викторин](#ai-генерация-викторин)

---

## Быстрый старт

### Требования

- **Python 3.11+**
- **Node.js 18+** (и npm)
- Никаких внешних сервисов не нужно: база `backend/quiz.db` **уже лежит в
  проекте и заполнена** тестовыми викторинами.

### 1. Backend

```bash
cd backend

# создать виртуальное окружение (по желанию, но рекомендуется)
python -m venv .venv
# Windows (cmd):
.venv\Scripts\activate
# macOS/Linux:
# source .venv/bin/activate

# установить зависимости
pip install -r requirements.txt

# создать .env из шаблона
# Windows (cmd):
copy .env.example .env
# macOS/Linux:
# cp .env.example .env

# запустить сервер
python -m uvicorn main:app --host 127.0.0.1 --port 8000
```

Backend поднимется на <http://127.0.0.1:8000>. Проверить, что всё живо:

```bash
curl http://127.0.0.1:8000/api/health
# {"status":"ok","admin_mode":false}
```

> При старте приложение вызывает `init_db()` и создаёт недостающие таблицы.
> Существующая заполненная база при этом не перезаписывается — викторины
> остаются на месте.

### 2. Frontend

В **отдельном** терминале:

```bash
cd frontend

npm install

npm run dev
```

Откройте <http://localhost:5173>. Vite проксирует запросы `/api/*` на
`http://127.0.0.1:8000` (см. `vite.config.js`), поэтому CORS в dev-режиме не
мешает.

### 3. Проверка работы

1. На главной появится каталог викторин.
2. Нажмите **«Пройти»** у любой викторины и ответьте на вопросы.
3. На экране результата увидите два блока: изменение **уровня** и изменение
   **веса** викторины.
4. Вернитесь к списку — порядок карточек перестроится, а в шапке обновится
   уровень. Кнопка **«Журнал»** покажет историю изменений уровня.

> Если каталог пуст, значит база не найдена. Проверьте `DB_PATH` в
> `backend/.env` (по умолчанию `quiz.db` — относительно папки `backend/`).

---

## Как устроена адаптация

### Два независимых веса

В системе одновременно живут **два разных числовых показателя**, и это
ключевой момент для понимания проекта:

| Показатель | Что описывает | Область действия | Хранится в |
|---|---|---|---|
| **Уровень пользователя** (`level`) | насколько силён конкретный пользователь | **персонально** (на пользователя) | `user_level.level` |
| **Вес викторины** (`weight`) | насколько сложна конкретная викторина | **глобально** (для всех пользователей) | `quizzes.weight` |

Оба измеряются по одной шкале **1..5**, и именно их сопоставление определяет,
что видит пользователь в каталоге. Но меняются они по разным правилам и с
разным смыслом:

- **Уровень** — это «сколько очков набрал игрок». Он растёт, когда игрок
  отвечает хорошо, и падает, когда отвечает плохо.
- **Вес** — это «реальная сложность теста». Он, наоборот, **уменьшается**,
  когда викторину прошли слишком легко, и **увеличивается**, когда её завалили.
  Так вес сходится к настоящей сложности викторины.

### Шкала весов

Единая шкала для уровня и веса — от `1` (очень легко) до `5` (очень сложно).

Соответствие меток сложности и чисел (`backend/models/db.py`):

| Метка `difficulty` | Числовой вес |
|---|---|
| `easy` | `1.0` |
| `medium` | `3.0` |
| `hard` | `5.0` |

Обратное преобразование числа в метку (`weight_to_difficulty`):

- вес `< 2.5` → `easy`
- вес `< 4.0` → `medium`
- иначе → `hard`

Границы и шаг:

- `WEIGHT_MIN = 1.0`, `WEIGHT_MAX = 5.0` — вес никогда не выходит за шкалу;
- `WEIGHT_STEP = 0.5` — за одно прохождение вес меняется ровно на полшага;
- `DEFAULT_WEIGHT = 3.0` — вес по умолчанию (для `medium`).

### Уровень пользователя (персональная адаптация)

- Старт: `level = 3`. Диапазон: `1..5`.
- Хранится в `user_level(user_id, level, updated_at)`.
- Пересчитывается при каждом прохождении по доле правильных ответов
  `correct_rate = correct / total` (код в
  [`_compute_new_level()`](backend/routers/quizzes.py:29)):

| `correct_rate` | Новый уровень |
|---|---|
| `> 0.8` (более 80 % правильных) | `level + 1` (не выше 5) |
| `< 0.5` (менее 50 % правильных) | `level - 1` (не ниже 1) |
| `0.5 … 0.8` | без изменений |

Каждое изменение уровня пишется в журнал `adaptation_log` с причиной вида
`correct_rate=40%`. Кнопка **«Сброс»** в интерфейсе вызывает `POST /api/reset`
и возвращает уровень к `3`, очищая журнал.

### Вес викторины (глобальная адаптация)

Вес меняется по **зеркальной** логике относительно уровня: викторина
«калибруется» по тому, как её прошли (код в
[`_compute_new_weight()`](backend/routers/quizzes.py:38)).

- `correct_rate > 0.8` — викторина оказалась **проще**, чем считалось →
  вес **уменьшается** на `0.5`.
- `correct_rate < 0.5` — викторина **сложнее**, чем считалось →
  вес **увеличивается** на `0.5`.
- иначе — вес не меняется.

Изменение веса:

- **глобальное** — вес викторины один для всех; если её завалит кто угодно,
  она «потяжелеет» для всех;
- записывается в отдельный журнал `quiz_weight_log(quiz_id, old_weight,
  new_weight, reason, created_at)` с той же причиной `correct_rate=…%`;
- **синхронизирует метку `difficulty`**: после смены веса `difficulty`
  пересчитывается через `weight_to_difficulty`, чтобы карточка в каталоге
  показывала актуальную сложность.

Благодаря этому викторина со временем «съезжает» к своему настоящему уровню:
лёгкий на деле тест, который все проходят на 100 %, опускается по весам к
`easy`, а «простой» тест, который все заваливают, поднимается к `hard`.

### Как это меняет каталог

Эндпоинт `GET /api/quizzes` сопоставляет уровень пользователя и вес каждой
викторины:

- пользователь считается «на весе `L`», где `L = его уровень` (1..5);
- викторина получает флаг `recommended = true`, если её вес отличается от
  уровня пользователя **не более чем на `RECOMMEND_TOLERANCE = 1.0`**
  (см. [`list_quizzes()`](backend/routers/quizzes.py:60));
- поддерживаются три режима сортировки:
  - `easy_to_hard` (по умолчанию) — по возрастанию веса;
  - `hard_to_easy` — по убыванию веса;
  - `level_first` — сначала рекомендованные (`recommended = true`), затем по
    близости веса к уровню пользователя.

Внутри любой группы выше оказываются более популярные викторины (по числу
прохождений `plays`), затем — более свежие. Поэтому после прохождения
викторины список мгновенно перестраивается: изменился уровень пользователя —
сдвинулась граница «рекомендованного», изменился вес викторины — сдвинулась
её позиция.

Фронтенд использует это двумя способами:

- переключатель **сортировки** в шапке каталога (компонент
  [`QuizSortFilter`](frontend/src/components/QuizSortFilter.jsx));
- **бесконечная прокрутка** — каталог грузится постранично (`limit`/`offset`),
  по 20 викторин за запрос.

### Полный пример одного прохождения

Пользователь со стартовым уровнем `3` проходит `medium`-викторину с весом `3.0`
и отвечает правильно на 5 из 5 (`correct_rate = 1.0`):

| Что | Было | Стало | Почему |
|---|---|---|---|
| Уровень пользователя | `3` | `4` | `correct_rate > 0.8` → `+1` |
| Вес викторины | `3.0` | `2.5` | `correct_rate > 0.8` → викторина проще, чем думали, `−0.5` |
| Метка `difficulty` | `medium` | `medium` | `2.5` всё ещё попадает в `[2.5, 4.0)` |
| Записи в журналах | — | `adaptation_log`, `quiz_weight_log` | причина `correct_rate=100%` |

После возврата в каталог викторина с весом `2.5` уже на границе с `easy`, а
граница «рекомендованного» для пользователя уровня `4` — это веса `[3.0, 5.0]`.
Список перестраивается автоматически.

---

## Структура проекта

```
quiz-factory/
├── backend/
│   ├── main.py            # точка входа: FastAPI, CORS, подключение роутеров
│   ├── config.py          # настройки из .env (ADMIN_MODE, CORS, USER_ID)
│   ├── schemas.py         # Pydantic-схемы запросов
│   ├── ai_service.py      # генерация вопросов (DeepSeek + OpenTDB fallback)
│   ├── seed_data.py       # скрипт тестовых данных (9 викторин)
│   ├── seed_data.json     # те же данные в JSON
│   ├── quiz.db            # SQLite-база (заполнена, лежит в проекте)
│   ├── requirements.txt
│   ├── .env.example       # шаблон конфигурации
│   ├── models/
│   │   ├── __init__.py    # реэкспорт публичных функций слоя данных
│   │   ├── db.py          # константы весов, подключение, схема, миграции
│   │   ├── level.py       # уровень пользователя и журнал адаптации
│   │   └── quizzes.py     # викторины, вопросы, результаты, журнал весов
│   └── routers/
│       ├── health.py      # GET /api/health
│       ├── quizzes.py     # каталог, прохождение и логика адаптации
│       ├── level.py       # уровень и сброс
│       └── admin.py       # генерация викторин (ADMIN_MODE)
└── frontend/
    ├── package.json
    ├── vite.config.js     # проксирование /api → backend
    └── src/
        ├── main.jsx
        ├── App.jsx        # каталог, бесконечная прокрутка, состояние
        ├── api.js         # axios-клиент к API
        ├── utils.js       # форматирование веса/дат, метаданные сложности
        └── components/
            ├── LevelPanel.jsx     # уровень, журнал адаптации, сброс
            ├── QuizCard.jsx       # карточка викторины (вес, «Рекомендуем»)
            ├── QuizPlayer.jsx     # прохождение и экран результата
            └── QuizSortFilter.jsx # выбор порядка сортировки
```

---

## Переменные окружения

Скопируйте `backend/.env.example` в `backend/.env`. Все переменные
опциональны — без них приложение работает с значениями по умолчанию.

| Переменная | По умолчанию | Назначение |
|---|---|---|
| `ADMIN_MODE` | `false` | включает `POST /api/admin/generate` |
| `API_TOKEN` | *(пусто)* | токен DeepSeek; без него используется OpenTDB |
| `BASE_URL` | `https://proxyapi.ru/` | OpenAI-совместимый эндпоинт |
| `AI_MODEL` | `deepseek-v4-flash` | модель генерации вопросов |
| `AI_TIMEOUT` | `60` | таймаут запроса к AI, сек |
| `AI_TEMPERATURE` | `0.7` | температура генерации |
| `OPENTDB_URL` | `https://opentdb.com/api.php` | fallback-источник вопросов |
| `DB_PATH` | `quiz.db` | путь к SQLite (относительный — от `backend/`) |
| `CORS_ORIGIN` | `http://localhost:5173` | разрешённый origin фронтенда |

---

## API

Все эндпоинты начинаются с `/api/`.

| Метод | Путь | Описание |
|---|---|---|
| `GET` | `/api/health` | статус сервиса и текущий `admin_mode` |
| `GET` | `/api/quizzes` | каталог: `limit`, `offset`, `sort` (`easy_to_hard` / `hard_to_easy` / `level_first`); элементы содержат `weight`, `recommended`, `question_count`, `plays` |
| `GET` | `/api/quizzes/{id}` | вопросы викторины **без** правильных ответов + `weight_history` |
| `POST` | `/api/quizzes/{id}/submit` | проверка ответов; тело `{"answers":[{"question_id":int,"selected":int}]}`; возвращает `total`, `correct`, `percent`, `correct_rate`, `old_level`, `new_level`, `changes`, `old_weight`, `new_weight`, `weight_changes`, `review` |
| `GET` | `/api/level` | текущий уровень, метка сложности и последние 5 записей `adaptation_log` |
| `POST` | `/api/reset` | сброс уровня к `3` и очистка `adaptation_log` |
| `POST` | `/api/admin/generate` | генерация викторины через AI (только при `ADMIN_MODE=true`); тело `{"topic","difficulty","count","title"}` |

Пример прохождения:

```bash
curl -X POST http://127.0.0.1:8000/api/quizzes/1/submit \
  -H "Content-Type: application/json" \
  -d '{"answers":[{"question_id":1,"selected":1},{"question_id":2,"selected":0}]}'
```

---

## Схема БД

SQLite, создаётся в `backend/quiz.db` функцией `init_db()`. Стандартный
`sqlite3`, без ORM.

- `quizzes(id, topic, difficulty, title, weight, created_by, created_at)`
- `questions(id, quiz_id, question, options JSON, correct, explanation, weight)`
- `quiz_results(id, quiz_id, user_id, total, correct, created_at)`
- `user_level(user_id PRIMARY KEY, level, updated_at)`
- `adaptation_log(id, user_id, quiz_id, old_level, new_level, reason, created_at)`
- `quiz_weight_log(id, quiz_id, old_weight, new_weight, reason, created_at)`

Поля `quizzes.weight` и `questions.weight` добавлены вместе с механизмом
адаптации. Для баз, созданных раньше, `init_db()` выполняет мягкую миграцию:
добавляет колонку `weight` и заполняет её значением из метки `difficulty`.

---

## AI-генерация викторин

Админский эндпоинт `POST /api/admin/generate` генерирует новую викторину и
кладёт её в общий пул. Работает только при `ADMIN_MODE=true`.

Основной источник — **DeepSeek** (OpenAI-совместимый API через proxyapi.ru):
модель возвращает JSON-массив вопросов с полями `question`, `options`,
`correct`, `explanation` и `weight`. Если токен не задан или запрос не удался,
автоматически используется **OpenTDB** как fallback. Для каждого вопроса вес
либо берётся из ответа модели, либо вычисляется из метки `difficulty` и всегда
ограничивается диапазоном `1..5`.

```bash
# включите ADMIN_MODE=true в backend/.env и задайте API_TOKEN, затем:
curl -X POST http://127.0.0.1:8000/api/admin/generate \
  -H "Content-Type: application/json" \
  -d '{"topic":"Космос","difficulty":"medium","count":5,"title":"Космос: новый набор"}'
```

> **Про ключ для тестирования.** В репозитории `API_TOKEN` пустой, поэтому
> генерация уходит на бесплатный fallback OpenTDB. Если проверяющий хочет
> протестировать именно генерацию через **AI (DeepSeek)** — автор проекта
> предоставит рабочий ключ по запросу: его нужно вписать в `API_TOKEN` в
> `backend/.env` и перезапустить backend.

> **Данные.** База `backend/quiz.db` уже заполнена тестовыми викторинами
> (9 штук: «Космос», «История России», «Программирование» × easy/medium/hard)
> и готова к запуску. Отдельный скрипт загрузки БД не требуется; при желании
> `python seed_data.py` (из `backend/`) добавляет отсутствующие викторины, а
> `python seed_data.py --reset` пересобирает их заново.


---

**User:**

[Tool]
{"path":"README.md","operation":"modified","notice":"You do not need to re-read the file, as you have seen all changes Proceed with the task using these changes as the new baseline."}
<environment_details>
# VSCode Visible Files
README.md

# VSCode Open Tabs
frontend/src/components/QuizPlayer.jsx,backend/_smoke_test2.py,README.md

# Recently Modified Files
These files have been modified since you last accessed them (file was just edited so you may need to re-read it before editing):
README.md

# Actively Running Terminals
## Terminal 2 (Active)
### Working Directory: `c:/Dev/quiz-factory/backend`
### Original command: `python -m uvicorn main:app --host 127.0.0.1 --port 8000`
## Terminal 3 (Active)
### Working Directory: `c:\Dev\quiz-factory\frontend`
### Original command: `npm run dev`

# Current Time
Current time in ISO 8601 UTC format: 2026-12-15T18:34:59.998Z
User time zone: Europe/Moscow, UTC+3:00

# Current Mode
<slug>code</slug>
<name>💻 Code</name>
<model>default</model>
You have not created a todo list yet. Create one with `update_todo_list` if your task is complicated or involves multiple steps.
</environment_details>

---

**Assistant:**

[Reasoning]
The README is written. Let me present the completion.
[Tool Use: attempt_completion]
Result: Я переписал [`README.md`](README.md) под актуальное состояние проекта (в коде появилась полноценная система весов, которой не было в исходном ТЗ) и подробно описал механизм адаптации.

Что вошло в README:

**Про веса и адаптацию (главный раздел)**
- Разделены **два независимых показателя**, которые легко спутать:
  - **Уровень пользователя** (`user_level.level`) — персональный, растёт при хороших ответах;
  - **Вес викторины** (`quizzes.weight`) — глобальный, «калибруется» по фактическим прохождениям.
- Описана единая шкала `1..5`, соответствие меток `easy/medium/hard` (1.0 / 3.0 / 5.0), обратное преобразование `weight_to_difficulty`, границы `WEIGHT_MIN/MAX` и шаг `WEIGHT_STEP = 0.5`.
- Таблицы правил:
  - уровень: `correct_rate > 0.8 → +1`, `< 0.5 → −1`, иначе без изменений (диапазон 1..5, старт 3);
  - вес: `> 0.8 → −0.5` (тест оказался проще), `< 0.5 → +0.5` (сложнее), иначе без изменений; синхронизация метки `difficulty`.
- Как это влияет на каталог: `recommended` при `|weight − level| ≤ RECOMMEND_TOLERANCE (1.0)`, три режима сортировки (`easy_to_hard`, `hard_to_easy`, `level_first`), приоритет популярности (`plays`) и свежести.
- Журналы `adaptation_log` и `quiz_weight_log` с причинами вида `correct_rate=…%`.
- **Полный пример** одного прохождения с конкретными числами (уровень 3→4, вес 3.0→2.5, метка остаётся `medium`).

**Гайд локального запуска**
- Требования (Python 3.11+, Node 18+), запуск backend (`pip install`, `.env` из шаблона, `uvicorn`), запуск frontend (`npm install`, `npm run dev`), проверка через `/api/health` и сценарий в UI.

**Прочие разделы**: структура проекта, таблица переменных окружения, полный список API-эндпоинтов с примером `submit`, схема БД (включая мягкую миграцию весов), раздел про AI-генерацию.

**По вашим пожеланиям**
- Гайда на загрузку БД из файла нет — вместо него явно отмечено, что `backend/quiz.db` уже заполнена (9 викторин) и готова к запуску; `seed_data.py` упомянут лишь как необязательный скрипт.
- Добавлена заметка, что для тестирования генерации именно через AI автор предоставит рабочий ключ (вписать в `API_TOKEN` в `backend/.env`); без ключа генерация уходит на fallback OpenTDB.

