**User:**

<user_message>
Сгенерируй тестовые данные для MVP.  Нужно 3 различные темы (популярные, на твой выбор), 3 теста с разным уровнем сложности по каждой теме. Сохрани эти данные в созданную базу данных и в отдельный json файл.
</user_message>
<environment_details>
# VSCode Visible Files
backend\_smoke.py

# VSCode Open Tabs
frontend/vite.config.js,frontend/src/index.css,frontend/src/App.jsx,AGENTS.md,backend/models.py,backend/ai_service.py,backend/main.py,backend/_smoke.py,backend/.env.example

# Current Time
Current time in ISO 8601 UTC format: 2026-12-15T16:15:23.012Z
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
backend/main.py
backend/models.py
backend/requirements.txt
frontend/
frontend/.oxlintrc.json
frontend/index.html
frontend/package-lock.json
frontend/package.json
frontend/README.md
frontend/vite.config.js
frontend/public/favicon.svg
frontend/public/icons.svg
frontend/src/App.css
frontend/src/App.jsx
frontend/src/index.css
frontend/src/main.jsx
frontend/src/assets/hero.png
frontend/src/assets/react.svg
frontend/src/assets/vite.svg
You have not created a todo list yet. Create one with `update_todo_list` if your task is complicated or involves multiple steps.
</environment_details>

---

**Assistant:**

[Reasoning]
Let me start by understanding the existing code structure. I need to read the backend files to understand the database schema and how to insert data.

Let me read the key files: models.py, main.py, ai_service.py.

The task: Generate test data for MVP. Need 3 different topics (popular, my choice), 3 tests with different difficulty levels per topic. Save to created database and to separate json file.

Let me first check the mandatory skill check - this is a code task, no skill applies. Proceed normally.

Let me read the files.
[Tool Use: read_file]
Path: backend/models.py
Mode: slice
Offset: 1
Limit: 2000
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
Limit: 2000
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
Limit: 2000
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
File: backend/models.py
  1 | """Слой доступа к данным Quiz Factory.
  2 | 
  3 | Используется стандартный модуль ``sqlite3`` без ORM. Все таблицы создаются
  4 | автоматически при старте приложения. Работает единственный пользователь
  5 | ``user_id = 1`` (без аутентификации).
  6 | """
  7 | 
  8 | import json
  9 | import os
 10 | import sqlite3
 11 | from datetime import datetime, timezone
 12 | from pathlib import Path
 13 | 
 14 | from dotenv import load_dotenv
 15 | 
 16 | # Загружаем переменные окружения из backend/.env (если файл есть).
 17 | load_dotenv()
 18 | 
 19 | # --- Константы ---------------------------------------------------------------
 20 | 
 21 | # Единственный пользователь приложения.
 22 | DEFAULT_USER_ID = 1
 23 | 
 24 | # Стартовый и границы уровня.
 25 | DEFAULT_LEVEL = 3
 26 | MIN_LEVEL = 1
 27 | MAX_LEVEL = 5
 28 | 
 29 | # Абсолютный путь к БД: относительный DB_PATH считается от папки backend/.
 30 | _BASE_DIR = Path(__file__).resolve().parent
 31 | _db_path_env = os.getenv("DB_PATH", "quiz.db")
 32 | if os.path.isabs(_db_path_env):
 33 |     DB_PATH = _db_path_env
 34 | else:
 35 |     DB_PATH = str(_BASE_DIR / _db_path_env)
 36 | 
 37 | 
 38 | # --- Служебные функции -------------------------------------------------------
 39 | 
 40 | def _now() -> str:
 41 |     """Текущее время в ISO 8601 (UTC)."""
 42 |     return datetime.now(timezone.utc).isoformat()
 43 | 
 44 | 
 45 | def get_connection() -> sqlite3.Connection:
 46 |     """Новое соединение с БД (по одному на вызов — безопасно в потоках)."""
 47 |     conn = sqlite3.connect(DB_PATH)
 48 |     conn.row_factory = sqlite3.Row
 49 |     conn.execute("PRAGMA foreign_keys = ON")
 50 |     return conn
 51 | 
 52 | 
 53 | def init_db() -> None:
 54 |     """Создаёт таблицы и гарантирует наличие записи уровня пользователя."""
 55 |     conn = get_connection()
 56 |     try:
 57 |         conn.executescript(
 58 |             """
 59 |             CREATE TABLE IF NOT EXISTS quizzes (
 60 |                 id          INTEGER PRIMARY KEY AUTOINCREMENT,
 61 |                 topic       TEXT    NOT NULL,
 62 |                 difficulty  TEXT    NOT NULL,
 63 |                 title       TEXT    NOT NULL,
 64 |                 created_by  TEXT    NOT NULL DEFAULT 'admin',
 65 |                 created_at  TEXT    NOT NULL
 66 |             );
 67 | 
 68 |             CREATE TABLE IF NOT EXISTS questions (
 69 |                 id          INTEGER PRIMARY KEY AUTOINCREMENT,
 70 |                 quiz_id     INTEGER NOT NULL,
 71 |                 question    TEXT    NOT NULL,
 72 |                 options     TEXT    NOT NULL,   -- JSON-массив вариантов
 73 |                 correct     INTEGER NOT NULL,   -- индекс правильного варианта
 74 |                 explanation TEXT,
 75 |                 FOREIGN KEY (quiz_id) REFERENCES quizzes (id) ON DELETE CASCADE
 76 |             );
 77 | 
 78 |             CREATE TABLE IF NOT EXISTS quiz_results (
 79 |                 id         INTEGER PRIMARY KEY AUTOINCREMENT,
 80 |                 quiz_id    INTEGER NOT NULL,
 81 |                 user_id    INTEGER NOT NULL,
 82 |                 total      INTEGER NOT NULL,
 83 |                 correct    INTEGER NOT NULL,
 84 |                 created_at TEXT    NOT NULL,
 85 |                 FOREIGN KEY (quiz_id) REFERENCES quizzes (id) ON DELETE CASCADE
 86 |             );
 87 | 
 88 |             CREATE TABLE IF NOT EXISTS user_level (
 89 |                 user_id    INTEGER PRIMARY KEY,
 90 |                 level      INTEGER NOT NULL,
 91 |                 updated_at TEXT    NOT NULL
 92 |             );
 93 | 
 94 |             CREATE TABLE IF NOT EXISTS adaptation_log (
 95 |                 id         INTEGER PRIMARY KEY AUTOINCREMENT,
 96 |                 user_id    INTEGER NOT NULL,
 97 |                 quiz_id    INTEGER,
 98 |                 old_level  INTEGER NOT NULL,
 99 |                 new_level  INTEGER NOT NULL,
100 |                 reason     TEXT    NOT NULL,
101 |                 created_at TEXT    NOT NULL
102 |             );
103 |             """
104 |         )
105 |         conn.execute(
106 |             "INSERT OR IGNORE INTO user_level (user_id, level, updated_at) "
107 |             "VALUES (?, ?, ?)",
108 |             (DEFAULT_USER_ID, DEFAULT_LEVEL, _now()),
109 |         )
110 |         conn.commit()
111 |     finally:
112 |         conn.close()
113 | 
114 | 
115 | # --- Уровень пользователя ----------------------------------------------------
116 | 
117 | def get_level(user_id: int = DEFAULT_USER_ID) -> int:
118 |     """Возвращает текущий уровень пользователя (по умолчанию 3)."""
119 |     conn = get_connection()
120 |     try:
121 |         row = conn.execute(
122 |             "SELECT level FROM user_level WHERE user_id = ?", (user_id,)
123 |         ).fetchone()
124 |         return row["level"] if row else DEFAULT_LEVEL
125 |     finally:
126 |         conn.close()
127 | 
128 | 
129 | def set_level(user_id: int, level: int) -> None:
130 |     """Устанавливает уровень пользователя с ограничением 1..5."""
131 |     level = max(MIN_LEVEL, min(MAX_LEVEL, int(level)))
132 |     conn = get_connection()
133 |     try:
134 |         conn.execute(
135 |             """
136 |             INSERT INTO user_level (user_id, level, updated_at)
137 |             VALUES (?, ?, ?)
138 |             ON CONFLICT(user_id) DO UPDATE SET
139 |                 level = excluded.level,
140 |                 updated_at = excluded.updated_at
141 |             """,
142 |             (user_id, level, _now()),
143 |         )
144 |         conn.commit()
145 |     finally:
146 |         conn.close()
147 | 
148 | 
149 | def level_to_difficulty(level: int) -> str:
150 |     """Сопоставляет уровень пользователя и сложность викторины."""
151 |     if level <= 2:
152 |         return "easy"
153 |     if level == 3:
154 |         return "medium"
155 |     return "hard"
156 | 
157 | 
158 | def log_adaptation(
159 |     user_id: int,
160 |     quiz_id: int | None,
161 |     old_level: int,
162 |     new_level: int,
163 |     reason: str,
164 | ) -> None:
165 |     """Пишет запись в журнал адаптации."""
166 |     conn = get_connection()
167 |     try:
168 |         conn.execute(
169 |             """
170 |             INSERT INTO adaptation_log
171 |                 (user_id, quiz_id, old_level, new_level, reason, created_at)
172 |             VALUES (?, ?, ?, ?, ?, ?)
173 |             """,
174 |             (user_id, quiz_id, old_level, new_level, reason, _now()),
175 |         )
176 |         conn.commit()
177 |     finally:
178 |         conn.close()
179 | 
180 | 
181 | def get_adaptation_log(
182 |     user_id: int = DEFAULT_USER_ID, limit: int = 5
183 | ) -> list[dict]:
184 |     """Последние ``limit`` записей журнала адаптации (сначала новые)."""
185 |     conn = get_connection()
186 |     try:
187 |         rows = conn.execute(
188 |             """
189 |             SELECT id, user_id, quiz_id, old_level, new_level,
190 |                    reason, created_at
191 |             FROM adaptation_log
192 |             WHERE user_id = ?
193 |             ORDER BY id DESC
194 |             LIMIT ?
195 |             """,
196 |             (user_id, limit),
197 |         ).fetchall()
198 |         return [dict(row) for row in rows]
199 |     finally:
200 |         conn.close()
201 | 
202 | 
203 | def reset(user_id: int = DEFAULT_USER_ID) -> int:
204 |     """Сбрасывает уровень к 3 и очищает журнал адаптации."""
205 |     conn = get_connection()
206 |     try:
207 |         conn.execute(
208 |             "DELETE FROM adaptation_log WHERE user_id = ?", (user_id,)
209 |         )
210 |         conn.execute(
211 |             "INSERT INTO user_level (user_id, level, updated_at) "
212 |             "VALUES (?, ?, ?) "
213 |             "ON CONFLICT(user_id) DO UPDATE SET "
214 |             "level = excluded.level, updated_at = excluded.updated_at",
215 |             (user_id, DEFAULT_LEVEL, _now()),
216 |         )
217 |         conn.commit()
218 |         return DEFAULT_LEVEL
219 |     finally:
220 |         conn.close()
221 | 
222 | 
223 | # --- Викторины и вопросы -----------------------------------------------------
224 | 
225 | def create_quiz(
226 |     topic: str,
227 |     difficulty: str,
228 |     title: str,
229 |     questions: list[dict],
230 |     created_by: str = "admin",
231 | ) -> int:
232 |     """Создаёт викторину с вопросами и возвращает её id.
233 | 
234 |     ``questions`` — список словарей вида
235 |     ``{"question": str, "options": list[str], "correct": int,
236 |     "explanation": str}``.
237 |     """
238 |     conn = get_connection()
239 |     try:
240 |         cursor = conn.execute(
241 |             """
242 |             INSERT INTO quizzes
243 |                 (topic, difficulty, title, created_by, created_at)
244 |             VALUES (?, ?, ?, ?, ?)
245 |             """,
246 |             (topic, difficulty, title, created_by, _now()),
247 |         )
248 |         quiz_id = cursor.lastrowid or 0
249 |         for q in questions:
250 |             conn.execute(
251 |                 """
252 |                 INSERT INTO questions
253 |                     (quiz_id, question, options, correct, explanation)
254 |                 VALUES (?, ?, ?, ?, ?)
255 |                 """,
256 |                 (
257 |                     quiz_id,
258 |                     q["question"],
259 |                     json.dumps(q["options"], ensure_ascii=False),
260 |                     int(q["correct"]),
261 |                     q.get("explanation", ""),
262 |                 ),
263 |             )
264 |         conn.commit()
265 |         return quiz_id
266 |     finally:
267 |         conn.close()
268 | 
269 | 
270 | def get_quizzes() -> list[dict]:
271 |     """Все викторины с количеством вопросов (сырые данные из БД)."""
272 |     conn = get_connection()
273 |     try:
274 |         rows = conn.execute(
275 |             """
276 |             SELECT q.id, q.topic, q.difficulty, q.title, q.created_by,
277 |                    q.created_at, COUNT(qu.id) AS question_count
278 |             FROM quizzes q
279 |             LEFT JOIN questions qu ON qu.quiz_id = q.id
280 |             GROUP BY q.id
281 |             ORDER BY q.created_at DESC, q.id DESC
282 |             """
283 |         ).fetchall()
284 |         return [dict(row) for row in rows]
285 |     finally:
286 |         conn.close()
287 | 
288 | 
289 | def get_quiz(quiz_id: int) -> dict | None:
290 |     """Метаданные викторины по id или ``None``."""
291 |     conn = get_connection()
292 |     try:
293 |         row = conn.execute(
294 |             "SELECT id, topic, difficulty, title, created_by, created_at "
295 |             "FROM quizzes WHERE id = ?",
296 |             (quiz_id,),
297 |         ).fetchone()
298 |         return dict(row) if row else None
299 |     finally:
300 |         conn.close()
301 | 
302 | 
303 | def get_questions(quiz_id: int, include_answers: bool = False) -> list[dict]:
304 |     """Вопросы викторины.
305 | 
306 |     При ``include_answers=False`` правильные ответы и пояснения не отдаются
307 |     (для клиента); при ``True`` возвращаются полностью (для проверки).
308 |     """
309 |     conn = get_connection()
310 |     try:
311 |         rows = conn.execute(
312 |             "SELECT id, question, options, correct, explanation "
313 |             "FROM questions WHERE quiz_id = ? ORDER BY id",
314 |             (quiz_id,),
315 |         ).fetchall()
316 |     finally:
317 |         conn.close()
318 | 
319 |     result: list[dict] = []
320 |     for row in rows:
321 |         item = {
322 |             "id": row["id"],
323 |             "question": row["question"],
324 |             "options": json.loads(row["options"]),
325 |         }
326 |         if include_answers:
327 |             item["correct"] = row["correct"]
328 |             item["explanation"] = row["explanation"]
329 |         result.append(item)
330 |     return result
331 | 
332 | 
333 | def save_result(quiz_id: int, user_id: int, total: int, correct: int) -> int:
334 |     """Сохраняет результат прохождения, возвращает id записи."""
335 |     conn = get_connection()
336 |     try:
337 |         cursor = conn.execute(
338 |             """
339 |             INSERT INTO quiz_results
340 |                 (quiz_id, user_id, total, correct, created_at)
341 |             VALUES (?, ?, ?, ?, ?)
342 |             """,
343 |             (quiz_id, user_id, total, correct, _now()),
344 |         )
345 |         conn.commit()
346 |         return cursor.lastrowid or 0
347 |     finally:
348 |         conn.close()
349 | 
[Tool]
File: backend/main.py
  1 | """Quiz Factory — FastAPI-приложение.
  2 | 
  3 | Роуты каталога викторин с адаптацией под уровень пользователя.
  4 | Запуск: ``uvicorn main:app --reload`` из папки backend/.
  5 | """
  6 | 
  7 | import os
  8 | from contextlib import asynccontextmanager
  9 | 
 10 | import uvicorn
 11 | from dotenv import load_dotenv
 12 | from fastapi import FastAPI, HTTPException
 13 | from fastapi.middleware.cors import CORSMiddleware
 14 | from pydantic import BaseModel, Field
 15 | 
 16 | import ai_service
 17 | import models
 18 | 
 19 | load_dotenv()
 20 | 
 21 | CORS_ORIGIN = os.getenv("CORS_ORIGIN", "http://localhost:5173")
 22 | ADMIN_MODE = os.getenv("ADMIN_MODE", "false").strip().lower() == "true"
 23 | USER_ID = models.DEFAULT_USER_ID
 24 | 
 25 | 
 26 | @asynccontextmanager
 27 | async def lifespan(app: FastAPI):
 28 |     """Создаёт БД при старте приложения."""
 29 |     models.init_db()
 30 |     yield
 31 | 
 32 | 
 33 | app = FastAPI(title="Quiz Factory API", version="1.0.0", lifespan=lifespan)
 34 | 
 35 | app.add_middleware(
 36 |     CORSMiddleware,
 37 |     allow_origins=[CORS_ORIGIN],
 38 |     allow_credentials=True,
 39 |     allow_methods=["*"],
 40 |     allow_headers=["*"],
 41 | )
 42 | 
 43 | 
 44 | # --- Схемы запросов ----------------------------------------------------------
 45 | 
 46 | class AnswerItem(BaseModel):
 47 |     """Один ответ пользователя."""
 48 | 
 49 |     question_id: int
 50 |     selected: int
 51 | 
 52 | 
 53 | class SubmitRequest(BaseModel):
 54 |     """Тело запроса на прохождение викторины."""
 55 | 
 56 |     answers: list[AnswerItem] = Field(default_factory=list)
 57 | 
 58 | 
 59 | class GenerateRequest(BaseModel):
 60 |     """Тело запроса на генерацию викторины (админ)."""
 61 | 
 62 |     topic: str
 63 |     difficulty: str = "medium"
 64 |     count: int = 5
 65 |     title: str | None = None
 66 | 
 67 | 
 68 | # --- Адаптация ---------------------------------------------------------------
 69 | 
 70 | def _adaptation_reason(rate: float) -> str:
 71 |     """Причина изменения уровня для журнала."""
 72 |     return f"correct_rate={round(rate * 100)}%"
 73 | 
 74 | 
 75 | def _compute_new_level(old_level: int, rate: float) -> int:
 76 |     """Правила изменения уровня по доле правильных ответов."""
 77 |     if rate > 0.8:
 78 |         return min(models.MAX_LEVEL, old_level + 1)
 79 |     if rate < 0.5:
 80 |         return max(models.MIN_LEVEL, old_level - 1)
 81 |     return old_level
 82 | 
 83 | 
 84 | # --- Служебные роуты ---------------------------------------------------------
 85 | 
 86 | @app.get("/api/health")
 87 | def health() -> dict:
 88 |     """Проверка доступности сервиса."""
 89 |     return {"status": "ok", "admin_mode": ADMIN_MODE}
 90 | 
 91 | 
 92 | # --- Викторины ---------------------------------------------------------------
 93 | 
 94 | @app.get("/api/quizzes")
 95 | def list_quizzes() -> list[dict]:
 96 |     """Список викторин с сортировкой под уровень пользователя.
 97 | 
 98 |     Подходящие по сложности викторины идут выше с ``recommended=true``,
 99 |     остальные — ниже с ``recommended=false``.
100 |     """
101 |     level = models.get_level(USER_ID)
102 |     target = models.level_to_difficulty(level)
103 | 
104 |     quizzes = models.get_quizzes()
105 |     for quiz in quizzes:
106 |         quiz["recommended"] = quiz["difficulty"] == target
107 | 
108 |     # Сначала свежие, затем стабильная сортировка: рекомендованные вверх.
109 |     quizzes.sort(key=lambda q: q["created_at"], reverse=True)
110 |     quizzes.sort(key=lambda q: q["recommended"], reverse=True)
111 | 
112 |     return [
113 |         {
114 |             "id": quiz["id"],
115 |             "topic": quiz["topic"],
116 |             "difficulty": quiz["difficulty"],
117 |             "title": quiz["title"],
118 |             "recommended": quiz["recommended"],
119 |             "question_count": quiz["question_count"],
120 |             "created_at": quiz["created_at"],
121 |         }
122 |         for quiz in quizzes
123 |     ]
124 | 
125 | 
126 | @app.get("/api/quizzes/{quiz_id}")
127 | def get_quiz(quiz_id: int) -> dict:
128 |     """Викторина с вопросами без правильных ответов."""
129 |     quiz = models.get_quiz(quiz_id)
130 |     if quiz is None:
131 |         raise HTTPException(status_code=404, detail="Викторина не найдена")
132 | 
133 |     questions = models.get_questions(quiz_id, include_answers=False)
134 |     return {
135 |         "id": quiz["id"],
136 |         "topic": quiz["topic"],
137 |         "difficulty": quiz["difficulty"],
138 |         "title": quiz["title"],
139 |         "created_at": quiz["created_at"],
140 |         "questions": questions,
141 |     }
142 | 
143 | 
144 | @app.post("/api/quizzes/{quiz_id}/submit")
145 | def submit_quiz(quiz_id: int, payload: SubmitRequest) -> dict:
146 |     """Проверка ответов, сохранение результата и адаптация уровня."""
147 |     quiz = models.get_quiz(quiz_id)
148 |     if quiz is None:
149 |         raise HTTPException(status_code=404, detail="Викторина не найдена")
150 | 
151 |     questions = models.get_questions(quiz_id, include_answers=True)
152 |     if not questions:
153 |         raise HTTPException(
154 |             status_code=400, detail="В викторине нет вопросов"
155 |         )
156 | 
157 |     answers_map = {item.question_id: item.selected for item in payload.answers}
158 | 
159 |     total = len(questions)
160 |     correct = 0
161 |     for question in questions:
162 |         selected = answers_map.get(question["id"])
163 |         if selected is not None and int(selected) == question["correct"]:
164 |             correct += 1
165 | 
166 |     percent = round(correct / total * 100, 1)
167 |     rate = correct / total
168 | 
169 |     old_level = models.get_level(USER_ID)
170 |     new_level = _compute_new_level(old_level, rate)
171 |     reason = _adaptation_reason(rate)
172 | 
173 |     if new_level != old_level:
174 |         models.log_adaptation(
175 |             USER_ID, quiz_id, old_level, new_level, reason
176 |         )
177 |         models.set_level(USER_ID, new_level)
178 |         direction = "повышен" if new_level > old_level else "понижен"
179 |         changes = f"Уровень {direction}: {old_level} → {new_level}"
180 |     else:
181 |         changes = f"Уровень не изменился: {old_level}"
182 | 
183 |     models.save_result(quiz_id, USER_ID, total, correct)
184 | 
185 |     return {
186 |         "quiz_id": quiz_id,
187 |         "total": total,
188 |         "correct": correct,
189 |         "percent": percent,
190 |         "correct_rate": round(rate, 2),
191 |         "old_level": old_level,
192 |         "new_level": new_level,
193 |         "changes": changes,
194 |     }
195 | 
196 | 
197 | # --- Уровень и сброс ---------------------------------------------------------
198 | 
199 | @app.get("/api/level")
200 | def get_level() -> dict:
201 |     """Текущий уровень пользователя и последние 5 записей журнала."""
202 |     level = models.get_level(USER_ID)
203 |     return {
204 |         "user_id": USER_ID,
205 |         "level": level,
206 |         "difficulty": models.level_to_difficulty(level),
207 |         "log": models.get_adaptation_log(USER_ID, 5),
208 |     }
209 | 
210 | 
211 | @app.post("/api/reset")
212 | def reset() -> dict:
213 |     """Сброс уровня к 3 и очистка журнала адаптации."""
214 |     level = models.reset(USER_ID)
215 |     return {"level": level, "message": "Уровень сброшен к 3"}
216 | 
217 | 
218 | # --- Админ: генерация --------------------------------------------------------
219 | 
220 | @app.post("/api/admin/generate")
221 | def admin_generate(payload: GenerateRequest) -> dict:
222 |     """Генерация викторины через AI (только при ADMIN_MODE=true)."""
223 |     if not ADMIN_MODE:
224 |         raise HTTPException(
225 |             status_code=403, detail="ADMIN_MODE выключен"
226 |         )
227 | 
228 |     result = ai_service.generate_quiz(
229 |         topic=payload.topic,
230 |         difficulty=payload.difficulty,
231 |         count=payload.count,
232 |         title=payload.title,
233 |     )
234 | 
235 |     questions = result["questions"]
236 |     if not questions:
237 |         raise HTTPException(
238 |             status_code=502, detail="Не удалось сгенерировать вопросы"
239 |         )
240 | 
241 |     quiz_id = models.create_quiz(
242 |         topic=result["topic"],
243 |         difficulty=result["difficulty"],
244 |         title=result["title"],
245 |         questions=questions,
246 |     )
247 | 
248 |     return {
249 |         "id": quiz_id,
250 |         "topic": result["topic"],
251 |         "difficulty": result["difficulty"],
252 |         "title": result["title"],
253 |         "count": len(questions),
254 |         "source": result["source"],
255 |     }
256 | 
257 | 
258 | if __name__ == "__main__":
259 |     uvicorn.run("main:app", host="127.0.0.1", port=8000, reload=True)
260 | 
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
 17 | load_dotenv()
 18 | 
 19 | API_TOKEN = os.getenv("API_TOKEN", "").strip()
 20 | BASE_URL = os.getenv("BASE_URL", "https://proxyapi.ru/").strip()
 21 | AI_MODEL = os.getenv("AI_MODEL", "deepseek-v4-flash").strip()
 22 | AI_TIMEOUT = float(os.getenv("AI_TIMEOUT", "60"))
 23 | AI_TEMPERATURE = float(os.getenv("AI_TEMPERATURE", "0.7"))
 24 | OPENTDB_URL = os.getenv(
 25 |     "OPENTDB_URL", "https://opentdb.com/api.php"
 26 | ).strip()
 27 | 
 28 | DIFFICULTIES = ("easy", "medium", "hard")
 29 | DEFAULT_DIFFICULTY = "medium"
 30 | 
 31 | 
 32 | def normalize_difficulty(difficulty: str | None) -> str:
 33 |     """Приводит сложность к одному из допустимых значений."""
 34 |     value = (difficulty or "").strip().lower()
 35 |     return value if value in DIFFICULTIES else DEFAULT_DIFFICULTY
 36 | 
 37 | 
 38 | def generate_quiz(
 39 |     topic: str,
 40 |     difficulty: str,
 41 |     count: int,
 42 |     title: str | None = None,
 43 | ) -> dict:
 44 |     """Генерирует викторину и возвращает её описание.
 45 | 
 46 |     Возвращаемый словарь:
 47 |     ``{"topic", "difficulty", "title", "source", "questions"}``,
 48 |     где ``questions`` — список словарей
 49 |     ``{"question", "options", "correct", "explanation"}``.
 50 |     """
 51 |     topic = (topic or "Общие знания").strip()
 52 |     difficulty = normalize_difficulty(difficulty)
 53 |     count = max(1, min(20, int(count or 5)))
 54 |     title = (title or "").strip() or f"{topic} — {difficulty}"
 55 | 
 56 |     questions = _generate_with_deepseek(topic, difficulty, count)
 57 |     source = "deepseek"
 58 | 
 59 |     if not questions:
 60 |         questions = _generate_with_opentdb(topic, difficulty, count)
 61 |         source = "opentdb"
 62 | 
 63 |     return {
 64 |         "topic": topic,
 65 |         "difficulty": difficulty,
 66 |         "title": title,
 67 |         "source": source,
 68 |         "questions": questions,
 69 |     }
 70 | 
 71 | 
 72 | # --- DeepSeek ----------------------------------------------------------------
 73 | 
 74 | def _chat_endpoint(base_url: str) -> str:
 75 |     """URL chat/completions для OpenAI-совместимого API."""
 76 |     return base_url.rstrip("/") + "/v1/chat/completions"
 77 | 
 78 | 
 79 | def _build_messages(topic: str, difficulty: str, count: int) -> list[dict]:
 80 |     """Формирует сообщения для чат-модели."""
 81 |     system = (
 82 |         "Ты генератор викторин. Отвечай строго валидным JSON без пояснений "
 83 |         "и без markdown-разметки."
 84 |     )
 85 |     user = (
 86 |         f"Сгенерируй викторину на тему «{topic}» сложности {difficulty}.\n"
 87 |         f"Ровно {count} вопросов. Верни JSON-массив объектов со полями:\n"
 88 |         '"question" — текст вопроса (строка),\n'
 89 |         '"options" — массив из 4 вариантов ответа (строки),\n'
 90 |         '"correct" — индекс правильного варианта (0..3),\n'
 91 |         '"explanation" — краткое пояснение правильного ответа (строка).\n'
 92 |         "Вопросы не должны повторяться."
 93 |     )
 94 |     return [
 95 |         {"role": "system", "content": system},
 96 |         {"role": "user", "content": user},
 97 |     ]
 98 | 
 99 | 
100 | def _generate_with_deepseek(
101 |     topic: str, difficulty: str, count: int
102 | ) -> list[dict]:
103 |     """Запрос к DeepSeek. При любой ошибке возвращает пустой список."""
104 |     if not API_TOKEN:
105 |         return []
106 | 
107 |     payload = {
108 |         "model": AI_MODEL,
109 |         "messages": _build_messages(topic, difficulty, count),
110 |         "temperature": AI_TEMPERATURE,
111 |     }
112 |     headers = {
113 |         "Authorization": f"Bearer {API_TOKEN}",
114 |         "Content-Type": "application/json",
115 |     }
116 | 
117 |     try:
118 |         response = httpx.post(
119 |             _chat_endpoint(BASE_URL),
120 |             json=payload,
121 |             headers=headers,
122 |             timeout=AI_TIMEOUT,
123 |         )
124 |         response.raise_for_status()
125 |         data = response.json()
126 |         content = data["choices"][0]["message"]["content"]
127 |         return _parse_questions(content, count)
128 |     except (httpx.HTTPError, KeyError, ValueError, TypeError):
129 |         return []
130 | 
131 | 
132 | def _parse_questions(text: str, count: int) -> list[dict]:
133 |     """Извлекает JSON-массив вопросов из ответа модели."""
134 |     if not text:
135 |         return []
136 | 
137 |     cleaned = text.strip()
138 |     # Убираем markdown-обёртку ```json ... ```
139 |     cleaned = re.sub(r"^```(?:json)?", "", cleaned).strip()
140 |     cleaned = re.sub(r"```$", "", cleaned).strip()
141 | 
142 |     # Берём фрагмент от первой '[' до последней ']'.
143 |     start = cleaned.find("[")
144 |     end = cleaned.rfind("]")
145 |     if start == -1 or end == -1 or end < start:
146 |         return []
147 | 
148 |     try:
149 |         raw = json.loads(cleaned[start:end + 1])
150 |     except json.JSONDecodeError:
151 |         return []
152 | 
153 |     if not isinstance(raw, list):
154 |         return []
155 | 
156 |     return _normalize_questions(raw, count)
157 | 
158 | 
159 | def _normalize_questions(raw: list, count: int) -> list[dict]:
160 |     """Валидирует и нормализует список вопросов."""
161 |     result: list[dict] = []
162 |     for item in raw:
163 |         if not isinstance(item, dict):
164 |             continue
165 |         question = str(item.get("question", "")).strip()
166 |         options = item.get("options")
167 |         if not question or not isinstance(options, list):
168 |             continue
169 |         options = [str(opt).strip() for opt in options if str(opt).strip()]
170 |         if len(options) < 2:
171 |             continue
172 |         try:
173 |             correct = int(item.get("correct", 0))
174 |         except (TypeError, ValueError):
175 |             correct = 0
176 |         if correct < 0 or correct >= len(options):
177 |             correct = 0
178 |         result.append(
179 |             {
180 |                 "question": question,
181 |                 "options": options,
182 |                 "correct": correct,
183 |                 "explanation": str(item.get("explanation", "")).strip(),
184 |             }
185 |         )
186 |         if len(result) >= count:
187 |             break
188 |     return result
189 | 
190 | 
191 | # --- OpenTDB (fallback) ------------------------------------------------------
192 | 
193 | def _generate_with_opentdb(
194 |     topic: str, difficulty: str, count: int
195 | ) -> list[dict]:
196 |     """Резервная генерация через OpenTDB. Ошибки гасятся в пустой список."""
197 |     params = {"amount": count, "type": "multiple"}
198 |     if difficulty in DIFFICULTIES:
199 |         params["difficulty"] = difficulty
200 | 
201 |     try:
202 |         response = httpx.get(
203 |             OPENTDB_URL, params=params, timeout=AI_TIMEOUT
204 |         )
205 |         response.raise_for_status()
206 |         data = response.json()
207 |     except (httpx.HTTPError, ValueError):
208 |         return []
209 | 
210 |     results = data.get("results")
211 |     if not isinstance(results, list):
212 |         return []
213 | 
214 |     questions: list[dict] = []
215 |     for item in results:
216 |         question = html.unescape(str(item.get("question", ""))).strip()
217 |         correct_answer = html.unescape(
218 |             str(item.get("correct_answer", ""))
219 |         ).strip()
220 |         incorrect = [
221 |             html.unescape(str(a)).strip()
222 |             for a in item.get("incorrect_answers", [])
223 |         ]
224 |         if not question or not correct_answer or not incorrect:
225 |             continue
226 | 
227 |         options = [correct_answer, *incorrect]
228 |         random.shuffle(options)
229 |         correct = options.index(correct_answer)
230 | 
231 |         questions.append(
232 |             {
233 |                 "question": question,
234 |                 "options": options,
235 |                 "correct": correct,
236 |                 "explanation": f"Правильный ответ: {correct_answer}",
237 |             }
238 |         )
239 |         if len(questions) >= count:
240 |             break
241 | 
242 |     return questions
243 | 
<environment_details>
# VSCode Visible Files
backend\_smoke.py

# VSCode Open Tabs
frontend/vite.config.js,frontend/src/index.css,frontend/src/App.jsx,AGENTS.md,backend/models.py,backend/ai_service.py,backend/main.py,backend/_smoke.py,backend/.env.example

# Current Time
Current time in ISO 8601 UTC format: 2026-12-15T16:15:28.019Z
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
Now let me look at the _smoke.py file to understand conventions, and requirements.txt.

Let me read _smoke.py and requirements.txt.
[Tool Use: read_file]
Path: backend/_smoke.py
Mode: slice
Offset: 1
Limit: 2000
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
Limit: 2000
Indentation: {
  "anchor_line": 1,
  "max_levels": 0,
  "max_lines": 0,
  "include_siblings": false,
  "include_header": false
}
[Tool Use: list_files]
Path: backend
Recursive: true

---

**User:**

[Tool]
File: backend/_smoke.py
Error: ENOENT: no such file or directory, stat 'c:\Dev\quiz-factory\backend\_smoke.py'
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
.env.example
ai_service.py
main.py
models.py
requirements.txt
<environment_details>
# VSCode Visible Files
backend\_smoke.py

# VSCode Open Tabs
frontend/vite.config.js,frontend/src/index.css,frontend/src/App.jsx,AGENTS.md,backend/models.py,backend/ai_service.py,backend/main.py,backend/_smoke.py,backend/.env.example

# Current Time
Current time in ISO 8601 UTC format: 2026-12-15T16:15:47.383Z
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
The _smoke.py file doesn't exist yet (it's in visible files but maybe just opened). Let me check the .env.example and README to understand conventions. Actually, let me focus on the task.

Task: Generate test data for MVP. Need 3 different topics (popular, my choice), 3 tests with different difficulty per topic = 9 quizzes total. Save these data into the created database and into a separate json file.

Plan:
1. Create a seed script `backend/seed_data.py` that:
   - Defines 9 quizzes (3 topics × 3 difficulties), each with questions.
   - Writes them into SQLite via `models.init_db()` and `models.create_quiz()`.
   - Exports the same data into a JSON file (e.g. `backend/seed_data.json` or root `seed_data.json`).
2. Run it to create the DB and populate it.

Topics popular: e.g. "Космос" (Space), "История России" (Russian history), "Программирование" (Programming). Or "Кино", "Музыка". Let me choose: 
- "Космос" (Space/Astronomy)
- "История" (World history) 
- "Программирование" (Programming / IT)

Each with easy, medium, hard quizzes. Each quiz should have maybe 5 questions. 3 topics × 3 difficulties × 5 questions = 45 questions. That's reasonable.

Let me design the data. I'll write a Python seed script with the data inline, and it also dumps JSON.

Let me check the .env.example for DB_PATH and check README quickly. Actually I have enough. Let me look at .env.example to be safe about DB path.

Let me just read .env.example and README quickly in parallel.

Actually I already have enough understanding. But let me check .env.example to know if there's a DB_PATH override.

Let me read .env.example.

Actually, let's just proceed. The DB path defaults to backend/quiz.db. The JSON file - where should it go? "в отдельный json файл" - a separate json file. I'll put it at `backend/seed_data.json` or root. Let me put it in backend/ since it's data-related. Actually maybe root `seed_data.json`. Hmm. I'll put it in backend/ alongside the script, since the script is there. Let me think - the structure in AGENTS.md shows backend/. I'll create `backend/seed_data.py` and `backend/seed_data.json`.

Wait, but .gitignore / .codeassistantignore blocks `build/`, `dist/`, `lib/`, etc. Not json. Fine.

Let me create the seed script. It should be idempotent - maybe clear existing quizzes first? The task says "Сохрани эти данные в созданную базу данных". Let me make the script reset the quizzes tables and insert fresh data, so re-running doesn't duplicate. Actually, to be safe, I'll add an option to clear existing quizzes. Let me make it clear the quizzes table by default (delete from quizzes; questions cascade). Hmm but that would delete admin-generated data. For a seed script, it's typical to have `--reset` flag. Let me just insert, but guard against duplicates by checking title. Simpler: the script deletes all quizzes then inserts (fresh seed). I'll add a note.

Actually let me make it: if quiz with same title exists, skip. That's idempotent and safe. Let me do that.

Let me write the data.

### Topic 1: Космос (Space)
Easy (Лёгкая):
1. Какая планета Солнечной системы самая большая? options: Юпитер, Сатурн, Земля, Марс → correct 0
2. Сколько планет в Солнечной системе? options: 8, 9, 7, 10 → 0
3. Как называется естественный спутник Земли? Луна, Фобос, Титан, Европа → 0
4. Какая звезда ближайшая к Земле? Солнце, Сириус, Проксима Центавра, Полярная → 0
5. Какая планета известна как «красная планета»? Марс, Венера, Юпитер, Меркурий → 0

Medium (Средняя):
1. Кто первым вышел в открытый космос? Алексей Леонов, Юрий Гагарин, Нил Армстронг, Базз Олдрин → 0
2. Как называется наша галактика? Млечный Путь, Андромеда, Треугольник, Большое Магелланово Облако → 0
3. У какой планеты больше всего спутников (по данным на 2024)? Сатурн, Юпитер, Уран, Нептун → 0
4. Какая планета вращается вокруг Солнца «лёжа на боку»? Уран, Венера, Нептун, Марс → 0
5. Что такое световой год? Расстояние, которое свет проходит за год, Время, за которое свет доходит до Земли, Период обращения Земли, Единица яркости звезды → 0

Hard (Сложная):
1. Как называется теория происхождения Вселенной из сингулярного состояния? Большой взрыв, Стационарное состояние, Пульсирующая Вселенная, Теория струн → 0
2. Какой аппарат первым достиг поверхности Марса? Марс-3, Curiosity, Perseverance, Viking 1 → 0 (Actually Марс-3 (СССР, 1971) first soft landing). Good.
3. Что такое горизонт событий чёрной дыры? Граница, за которой ничего не может вернуться, Поверхность чёрной дыры, Центр чёрной дыры, Зона аккреционного диска → 0
4. Как называется эффект смещения спектра удаляющихся галактик? Красное смещение, Гравитационное линзирование, Эффект Доплера... wait red shift is a Doppler effect. Let me phrase: "Как называется увеличение длины волны света от удаляющихся объектов?" Красное смещение, Синее смещение, Реликтовое излучение, Аберрация → 0
5. Какова примерная скорость света в вакууме? 300 000 км/с, 150 000 км/с, 1 000 000 км/с, 30 000 км/с → 0

I keep correct index 0 for all which is fine but let me vary correct positions for realism. Actually to make it look natural, let me shuffle correct answers. I'll place correct at varying indices.

Let me redo with varied correct indices.

### Topic 2: История России (Russian history) — popular
Easy:
1. В каком году произошло Крещение Руси? 988, 1054, 862, 1147 → correct at index 0
2. Кто был первым царём всея Руси? Иван IV Грозный, Пётр I, Иван III, Борис Годунов → index 0
3. В каком году был основан Санкт-Петербург? 1703, 1712, 1721, 1699 → index 0
4. Кто основал Москву? Юрий Долгорукий, Владимир Мономах, Андрей Боголюбский, Иван Калита → index 0
5. Какое событие произошло в 1861 году? Отмена крепостного права, ... 

Medium:
1. В каком году произошла Полтавская битва? 1709, ...
2. Кто был первым президентом России? Борис Ельцин, ...
3. В каком году состоялась Куликовская битва? 1380, ...
4. Кто возглавил Второе народное ополчение 1612 года? Кузьма Минин и Дмитрий Пожарский, ...
5. Какая война завершилась Брестским миром 1918 года? Первая мировая...

Hard:
1. В каком году был принят Соборное уложение? 1649, ...
2. Кто провёл денежную реформу 1897 года (введение золотого рубля)? Сергей Витте, ...
3. Как назывался мирный договор, завершивший Русско-японскую войну 1905 года? Портсмутский мир, ...
4. В каком году произошло восстание декабристов? 1825, ...
5. Кто был главой Временного правительства в 1917 году? Александр Керенский, ...

### Topic 3: Программирование (Programming)
Easy:
1. Что означает аббревиатура HTML? ...
2. Какая структура данных работает по принципу «первым пришёл — первым вышел»? Очередь (queue), Стек, Дерево, Граф → 
3. Как называется символ для обозначения переменной... hmm
4. Что такое git? Система контроля версий, ...
5. Какой язык программирования выполняется в браузере? JavaScript, ...

Medium:
1. Что такое Big-O нотация? Оценка сложности алгоритма, ...
2. Какая структура данных LIFO? Стек, ...
3. Что такое рекурсия? Функция, вызывающая саму себя, ...
4. Что такое HTTP-код 404? Не найдено, ...
5. Какая база данных является реляционной? PostgreSQL, MongoDB, Redis, Neo4j → 

Hard:
1. Что такое нормализация базы данных? ...
2. Какая сортировка в среднем имеет сложность O(n log n)? Быстрая сортировка (quicksort), ...
3. Что такое идемпотентность? Свойство операции давать один и тот же результат при повторном выполнении, ...
4. Какой протокол обеспечивает шифрование HTTP? HTTPS/TLS, ...
5. Что такое CAP-теорема? ...

OK. I need to be careful with correct answers. Let me construct data carefully with varied correct indices.

Let me write out the JSON structure:

```json
{
  "generated_at": "...",
  "topics": [
    {
      "topic": "Космос",
      "quizzes": [
        {
          "difficulty": "easy",
          "title": "Космос — для начинающих",
          "questions": [ {"question":..., "options":[...], "correct":n, "explanation":"..."} ]
        },
        ...
      ]
    },
    ...
  ]
}
```

And the seed script imports models and inserts.

Actually simpler: define a flat list of quizzes in Python, each with topic, difficulty, title, questions. Then:
- Write JSON with that list.
- Insert into DB.

Let me create the script `backend/seed_data.py`. It will:
1. `models.init_db()`
2. For each quiz, check existing title; if not exist, `models.create_quiz(...)`.
3. Write JSON file.

Let me also handle the DB path. Use models.DB_PATH.

Now, JSON file location: `backend/seed_data.json`. Let me use `_BASE_DIR` logic similar to models. Actually I'll write next to the script.

Let me now write the script with all data. I need to be careful to produce valid Python.

Let me define data as a list of dicts.

I'll write it now. Let me carefully craft 45 questions.

Let me write the code.

For correct indices, I'll vary.

Let me build the topics.

TOPIC "Космос":
easy questions:
1. Q: "Какая планета Солнечной системы самая большая?" options: ["Сатурн", "Юпитер", "Нептун", "Земля"] correct 1, expl "Юпитер — крупнейшая планета Солнечной системы."
2. Q: "Сколько планет в Солнечной системе?" options: ["8", "9", "7", "10"] correct 0, expl "С 2006 года — 8 планет."
3. Q: "Как называется естественный спутник Земли?" options: ["Титан", "Фобос", "Луна", "Европа"] correct 2
4. Q: "Какая звезда ближайшая к Земле?" options: ["Сириус", "Полярная", "Проксима Центавра", "Солнце"] correct 3
5. Q: "Какую планету называют «красной планетой»?" options: ["Венера", "Марс", "Меркурий", "Юпитер"] correct 1

medium:
1. Q: "Кто первым вышел в открытый космос?" options: ["Юрий Гагарин", "Алексей Леонов", "Нил Армстронг", "Базз Олдрин"] correct 1
2. Q: "Как называется наша галактика?" options: ["Андромеда", "Треугольник", "Млечный Путь", "Большое Магелланово Облако"] correct 2
3. Q: "Какая планета вращается вокруг Солнца «лёжа на боку»?" options: ["Уран", "Венера", "Нептун", "Марс"] correct 0
4. Q: "Что такое световой год?" options: ["Время, за которое свет доходит до Земли", "Расстояние, которое свет проходит за год", "Период обращения Земли вокруг Солнца", "Единица измерения яркости звезды"] correct 1
5. Q: "Какой газ преобладает в атмосфере Венеры?" options: ["Кислород", "Азот", "Углекислый газ", "Водород"] correct 2

hard:
1. Q: "Как называется теория происхождения Вселенной из сверхплотного состояния?" options: ["Теория стационарного состояния", "Большой взрыв", "Теория струн", "Гипотеза панспермии"] correct 1
2. Q: "Какой аппарат первым совершил мягкую посадку на Марс?" options: ["Марс-3", "Viking 1", "Curiosity", "Perseverance"] correct 0, expl "«Марс-3» (СССР, 1971)."
3. Q: "Что такое горизонт событий чёрной дыры?" options: ["Поверхность чёрной дыры", "Граница, за которой ничего не может вернуться", "Центр чёрной дыры", "Зона аккреционного диска"] correct 1
4. Q: "Как называется увеличение длины волны света от удаляющихся объектов?" options: ["Красное смещение", "Синее смещение", "Реликтовое излучение", "Аберрация света"] correct 0
5. Q: "Какова примерная скорость света в вакууме?" options: ["30 000 км/с", "150 000 км/с", "300 000 км/с", "1 000 000 км/с"] correct 2

TOPIC "История России":
easy:
1. Q: "В каком году произошло Крещение Руси?" options: ["862", "988", "1054", "1147"] correct 1
2. Q: "Кто был первым царём всея Руси?" options: ["Пётр I", "Иван IV Грозный", "Иван III", "Борис Годунов"] correct 1
3. Q: "В каком году был основан Санкт-Петербург?" options: ["1703", "1712", "1721", "1699"] correct 0
4. Q: "Кто считается основателем Москвы?" options: ["Владимир Мономах", "Юрий Долгорукий", "Андрей Боголюбский", "Иван Калита"] correct 1
5. Q: "Какое событие произошло в 1861 году?" options: ["Отмена крепостного права", "Отечественная война", "Восстание декабристов", "Основание Москвы"] correct 0

medium:
1. Q: "В каком году произошла Полтавская битва?" options: ["1700", "1709", "1721", "1725"] correct 1
2. Q: "Кто возглавил Второе народное ополчение 1612 года?" options: ["Кузьма Минин и Дмитрий Пожарский", "Иван Болотников", "Степан Разин", "Емельян Пугачёв"] correct 0
3. Q: "В каком году состоялась Куликовская битва?" options: ["1240", "1380", "1480", "1552"] correct 1
4. Q: "Какая война завершилась Брестским миром в 1918 году?" options: ["Русско-японская", "Первая мировая", "Крымская", "Гражданская"] correct 1
5. Q: "Кто был первым президентом России?" options: ["Михаил Горбачёв", "Борис Ельцин", "Владимир Путин", "Николай Рыжков"] correct 1

hard:
1. Q: "В каком году было принято Соборное уложение?" options: ["1497", "1550", "1649", "1714"] correct 2
2. Q: "Кто провёл денежную реформу 1897 года (введение золотого рубля)?" options: ["Пётр Столыпин", "Сергей Витте", "Николай Бунге", "Иван Вышнеградский"] correct 1
3. Q: "Как назывался мирный договор, завершивший Русско-японскую войну 1905 года?" options: ["Портсмутский мир", "Брестский мир", "Сан-Стефанский мир", "Парижский мир"] correct 0
4. Q: "В каком году произошло восстание декабристов?" options: ["1812", "1825", "1861", "1881"] correct 1
5. Q: "Кто возглавлял Временное правительство в 1917 году?" options: ["Владимир Ленин", "Александр Керенский", "Георгий Львов"... hmm Львов was first head. Let me ask "последним главой" → Керенский. Better: "Кто был главой Временного правительства с июля 1917 года?" → Керенский. options: ["Георгий Львов", "Александр Керенский", "Павел Милюков", "Александр Гучков"] correct 1.

TOPIC "Программирование":
easy:
1. Q: "Что такое HTML?" options: ["Язык разметки гипертекста", "Язык программирования", "База данных", "Протокол передачи данных"] correct 0
2. Q: "Какая структура данных работает по принципу «первым пришёл — первым вышел»?" options: ["Стек", "Очередь", "Дерево", "Граф"] correct 1
3. Q: "Что такое Git?" options: ["Система контроля версий", "Текстовый редактор", "Операционная система", "База данных"] correct 0
4. Q: "Какой язык программирования выполняется в браузере?" options: ["Python", "Java", "JavaScript", "C++"] correct 2
5. Q: "Как называется значение, которое возвращает функция, если ничего не вернула в Python?" options: ["0", "None", "null", "undefined"] correct 1

medium:
1. Q: "Что такое рекурсия?" options: ["Вызов функцией самой себя", "Бесконечный цикл", "Копирование массива", "Сортировка данных"] correct 0
2. Q: "Какая структура данных работает по принципу LIFO?" options: ["Очередь", "Стек", "Связный список", "Хеш-таблица"] correct 1
3. Q: "Что означает HTTP-код 404?" options: ["Ошибка сервера", "Успешно", "Не найдено", "Нет доступа"] correct 2
4. Q: "Какая из перечисленных баз данных является реляционной?" options: ["MongoDB", "Redis", "PostgreSQL", "Neo4j"] correct 2
5. Q: "Что такое Big-O нотация?" options: ["Оценка сложности алгоритма", "Тип данных", "Формат файла", "Паттерн проектирования"] correct 0

hard:
1. Q: "Что такое идемпотентность операции?" options: ["Свойство давать одинаковый результат при повторном выполнении", "Способность к параллельному выполнению", "Атомарность транзакции", "Возможность отмены операции"] correct 0
2. Q: "Какая сортировка в среднем имеет сложность O(n log n)?" options: ["Пузырьковая сортировка", "Сортировка вставками", "Быстрая сортировка", "Сортировка выбором"] correct 2
3. Q: "Что такое нормализация базы данных?" options: ["Организация данных для устранения избыточности", "Сжатие файлов БД", "Шифрование данных", "Резервное копирование"] correct 0
4. Q: "Что гласит CAP-теорема?" options: ["Из трёх свойств (согласованность, доступность, устойчивость к разделению) можно гарантировать не более двух", "Любую задачу можно решить за полиномиальное время", "Сложность алгоритма растёт экспоненциально", "Кэш всегда быстрее диска"] correct 0
5. Q: "Какой протокол обеспечивает шифрование трафика HTTP?" options: ["FTP", "TLS", "SMTP", "UDP"] correct 1

Good. Now titles:
- Космос: 
  - easy: "Космос для начинающих"
  - medium: "Космос: средний уровень"
  - hard: "Космос: для знатоков"
- История России:
  - easy: "История России: основы"
  - medium: "История России: ключевые события"
  - hard: "История России: даты и детали"
- Программирование:
  - easy: "Программирование для новичков"
  - medium: "Программирование: основы разработки"
  - hard: "Программирование: продвинутые темы"

Now write script.

I'll structure the script so data is defined in a function returning list of quizzes, then it inserts and dumps JSON.

Let me write it. I'll use `json` and `os`, `sys`. Add path handling so it can be run from backend dir. Use relative import of models - since models.py is in same dir, `import models` works when run from backend/. But if run from root as `python backend/seed_data.py`, the script dir isn't in sys.path? Actually Python adds the script's directory to sys.path[0], so `import models` works regardless of cwd. Good. But models computes DB_PATH relative to its own file, so fine.

Let me write the file.

I'll include a `--force`/reset behavior: default skip existing titles; `--reset` deletes all quizzes first.

Let me write.

Also should I create the json at backend/seed_data.json. Yes.

Let me write the code now.

I'll add `if __name__ == "__main__":`.

Now, running: `python backend/seed_data.py`. But does the environment have python and the deps? models imports dotenv. python-dotenv is in requirements. Should be installed presumably. Let me try running.

Let me write the file first.

Let me create a todo list since multi-step.

Actually the task is moderately complex: create data file + seed script + run. Let me create todos.

Let me proceed with writing the seed script.

I'll write with write_to_file.

Let me construct the Python dict data carefully.

Now the script:

```python
"""Тестовые данные для MVP Quiz Factory.

Скрипт заполняет базу данных 9 викторинами (3 темы × 3 уровня сложности)
и выгружает те же данные в отдельный JSON-файл.

Запуск из папки backend/:
    python seed_data.py
    python seed_data.py --reset   # очистить викторины перед заливкой
"""

import argparse
import json
import sys
from pathlib import Path

import models

_BASE_DIR = Path(__file__).resolve().parent
JSON_PATH = _BASE_DIR / "seed_data.json"

SEED_QUIZZES = [ ... ]
```

Then functions.

Let me write.

For each quiz entry:
```python
{
    "topic": "Космос",
    "difficulty": "easy",
    "title": "Космос для начинающих",
    "questions": [
        {
            "question": "...",
            "options": [...],
            "correct": 1,
            "explanation": "...",
        },
        ...
    ],
},
```

Now insert function:
```python
def _existing_titles() -> set[str]:
    return {q["title"] for q in models.get_quizzes()}

def seed(reset: bool = False) -> dict:
    models.init_db()
    if reset:
        _clear_quizzes()
    existing = _existing_titles()
    created = 0
    skipped = 0
    ids = []
    for quiz in SEED_QUIZZES:
        if quiz["title"] in existing:
            skipped += 1
            continue
        quiz_id = models.create_quiz(
            topic=quiz["topic"],
            difficulty=quiz["difficulty"],
            title=quiz["title"],
            questions=quiz["questions"],
            created_by="seed",
        )
        ids.append(quiz_id)
        created += 1
    export_json()
    return {"created": created, "skipped": skipped, "ids": ids}
```

_clear_quizzes: use models.get_connection, delete from questions, quizzes.
```python
def _clear_quizzes() -> None:
    conn = models.get_connection()
    try:
        conn.execute("DELETE FROM questions")
        conn.execute("DELETE FROM quizzes")
        conn.commit()
    finally:
        conn.close()
```

export_json:
```python
def export_json() -> Path:
    payload = {
        "topics": [],
    }
    # group by topic preserving order
    grouped: dict[str, list] = {}
    for quiz in SEED_QUIZZES:
        grouped.setdefault(quiz["topic"], []).append(quiz)
    for topic, quizzes in grouped.items():
        payload["topics"].append({
            "topic": topic,
            "quizzes": [
                {
                    "difficulty": q["difficulty"],
                    "title": q["title"],
                    "questions": q["questions"],
                }
                for q in quizzes
            ],
        })
    JSON_PATH.write_text(json.dumps(payload, ensure_ascii=False, indent=2), encoding="utf-8")
    return JSON_PATH
```

main with argparse, print summary.

Let me write it fully now.

One concern: `models.get_quizzes()` returns rows with title. Good.

Let me write the file.
I have the schema and API context. Now I'll create a seed script with 9 quizzes (3 topics × 3 difficulty levels) that populates the SQLite DB and exports a JSON file.


[Tool Use: update_todo_list]
Todos: [-] Создать скрипт seed_data.py с тестовыми данными (3 темы × 3 уровня)
[ ] Запустить скрипт: залить данные в БД и выгрузить JSON
[ ] Проверить содержимое БД и JSON-файла

---

**User:**

[Tool]
Todo list updated successfully.
<environment_details>
# VSCode Visible Files
backend\_smoke.py

# VSCode Open Tabs
frontend/vite.config.js,frontend/src/index.css,frontend/src/App.jsx,AGENTS.md,backend/models.py,backend/ai_service.py,backend/main.py,backend/_smoke.py,backend/.env.example

# Current Time
Current time in ISO 8601 UTC format: 2026-12-15T16:16:31.551Z
User time zone: Europe/Moscow, UTC+3:00

# Current Mode
<slug>code</slug>
<name>💻 Code</name>
<model>default</model>
====

REMINDERS

Below is your current list of reminders for this task. Keep them updated as you progress.

| # | Content | Status |
|---|---------|--------|
| 1 | Создать скрипт seed_data.py с тестовыми данными (3 темы × 3 уровня) | In Progress |
| 2 | Запустить скрипт: залить данные в БД и выгрузить JSON | Pending |
| 3 | Проверить содержимое БД и JSON-файла | Pending |


IMPORTANT: When task status changes, remember to call the `update_todo_list` tool to update your progress.

</environment_details>

---

**Assistant:**

[Reasoning]
Now let me write the seed script.
[Tool Use: write_to_file]
Path: backend/seed_data.py
Content: """Тестовые данные для MVP Quiz Factory.

Скрипт заполняет базу данных 9 викторинами (3 популярные темы × 3 уровня
сложности) и выгружает те же данные в отдельный JSON-файл.

Запуск из папки backend/:
    python seed_data.py            # добавить отсутствующие викторины
    python seed_data.py --reset    # очистить викторины и залить заново
"""

import argparse
import json
from pathlib import Path

import models

_BASE_DIR = Path(__file__).resolve().parent
JSON_PATH = _BASE_DIR / "seed_data.json"


# --- Данные ------------------------------------------------------------------
# Три популярные темы: Космос, История России, Программирование.
# По каждой теме — три викторины разной сложности (easy / medium / hard).

SEED_QUIZZES: list[dict] = [
    # === Космос =============================================================
    {
        "topic": "Космос",
        "difficulty": "easy",
        "title": "Космос для начинающих",
        "questions": [
            {
                "question": "Какая планета Солнечной системы самая большая?",
                "options": ["Сатурн", "Юпитер", "Нептун", "Земля"],
                "correct": 1,
                "explanation": "Юпитер — крупнейшая планета Солнечной системы.",
            },
            {
                "question": "Сколько планет в Солнечной системе?",
                "options": ["8", "9", "7", "10"],
                "correct": 0,
                "explanation": "С 2006 года официально 8 планет.",
            },
            {
                "question": "Как называется естественный спутник Земли?",
                "options": ["Титан", "Фобос", "Луна", "Европа"],
                "correct": 2,
                "explanation": "Луна — единственный естественный спутник Земли.",
            },
            {
                "question": "Какая звезда ближайшая к Земле?",
                "options": ["Сириус", "Полярная", "Проксима Центавра", "Солнце"],
                "correct": 3,
                "explanation": "Солнце — ближайшая к Земле звезда.",
            },
            {
                "question": "Какую планету называют «красной планетой»?",
                "options": ["Венера", "Марс", "Меркурий", "Юпитер"],
                "correct": 1,
                "explanation": "Марс имеет красноватый цвет из-за оксида железа.",
            },
        ],
    },
    {
        "topic": "Космос",
        "difficulty": "medium",
        "title": "Космос: средний уровень",
        "questions": [
            {
                "question": "Кто первым вышел в открытый космос?",
                "options": [
                    "Юрий Гагарин",
                    "Алексей Леонов",
                    "Нил Армстронг",
                    "Базз Олдрин",
                ],
                "correct": 1,
                "explanation": "Алексей Леонов — 18 марта 1965 года.",
            },
            {
                "question": "Как называется наша галактика?",
                "options": [
                    "Андромеда",
                    "Треугольник",
                    "Млечный Путь",
                    "Большое Магелланово Облако",
                ],
                "correct": 2,
                "explanation": "Наша галактика — Млечный Путь.",
            },
            {
                "question": "Какая планета вращается вокруг Солнца «лёжа на боку»?",
                "options": ["Уран", "Венера", "Нептун", "Марс"],
                "correct": 0,
                "explanation": "Наклон оси Урана около 98°.",
            },
            {
                "question": "Что такое световой год?",
                "options": [
                    "Время, за которое свет доходит до Земли",
                    "Расстояние, которое свет проходит за год",
                    "Период обращения Земли вокруг Солнца",
                    "Единица измерения яркости звезды",
                ],
                "correct": 1,
                "explanation": "Световой год — единица расстояния, ~9,46 трлн км.",
            },
            {
                "question": "Какой газ преобладает в атмосфере Венеры?",
                "options": ["Кислород", "Азот", "Углекислый газ", "Водород"],
                "correct": 2,
                "explanation": "Атмосфера Венеры на ~96% состоит из CO₂.",
            },
        ],
    },
    {
        "topic": "Космос",
        "difficulty": "hard",
        "title": "Космос: для знатоков",
        "questions": [
            {
                "question": (
                    "Как называется теория происхождения Вселенной "
                    "из сверхплотного состояния?"
                ),
                "options": [
                    "Теория стационарного состояния",
                    "Большой взрыв",
                    "Теория струн",
                    "Гипотеза панспермии",
                ],
                "correct": 1,
                "explanation": "Теория Большого взрыва.",
            },
            {
                "question": "Какой аппарат первым совершил мягкую посадку на Марс?",
                "options": ["Марс-3", "Viking 1", "Curiosity", "Perseverance"],
                "correct": 0,
                "explanation": "Советский «Марс-3» в 1971 году.",
            },
            {
                "question": "Что такое горизонт событий чёрной дыры?",
                "options": [
                    "Поверхность чёрной дыры",
                    "Граница, за которой ничего не может вернуться",
                    "Центр чёрной дыры",
                    "Зона аккреционного диска",
                ],
                "correct": 1,
                "explanation": "Граница невозврата, включая свет.",
            },
            {
                "question": (
                    "Как называется увеличение длины волны света "
                    "от удаляющихся объектов?"
                ),
                "options": [
                    "Красное смещение",
                    "Синее смещение",
                    "Реликтовое излучение",
                    "Аберрация света",
                ],
                "correct": 0,
                "explanation": "Красное смещение (эффект Доплера).",
            },
            {
                "question": "Какова примерная скорость света в вакууме?",
                "options": ["30 000 км/с", "150 000 км/с", "300 000 км/с", "1 000 000 км/с"],
                "correct": 2,
                "explanation": "≈299 792 км/с, округлённо 300 000 км/с.",
            },
        ],
    },
    # === История России =====================================================
    {
        "topic": "История России",
        "difficulty": "easy",
        "title": "История России: основы",
        "questions": [
            {
                "question": "В каком году произошло Крещение Руси?",
                "options": ["862", "988", "1054", "1147"],
                "correct": 1,
                "explanation": "Крещение Руси при князе Владимире — 988 год.",
            },
            {
                "question": "Кто был первым царём всея Руси?",
                "options": [
                    "Пётр I",
                    "Иван IV Грозный",
                    "Иван III",
                    "Борис Годунов",
                ],
                "correct": 1,
                "explanation": "Иван IV венчался на царство в 1547 году.",
            },
            {
                "question": "В каком году был основан Санкт-Петербург?",
                "options": ["1703", "1712", "1721", "1699"],
                "correct": 0,
                "explanation": "Город основан Петром I в 1703 году.",
            },
            {
                "question": "Кто считается основателем Москвы?",
                "options": [
                    "Владимир Мономах",
                    "Юрий Долгорукий",
                    "Андрей Боголюбский",
                    "Иван Калита",
                ],
                "correct": 1,
                "explanation": "Юрий Долгорукий, первое упоминание — 1147 год.",
            },
            {
                "question": "Какое событие произошло в 1861 году?",
                "options": [
                    "Отмена крепостного права",
                    "Отечественная война",
                    "Восстание декабристов",
                    "Основание Москвы",
                ],
                "correct": 0,
                "explanation": "Манифест Александра II об отмене крепостного права.",
            },
        ],
    },
    {
        "topic": "История России",
        "difficulty": "medium",
        "title": "История России: ключевые события",
        "questions": [
            {
                "question": "В каком году произошла Полтавская битва?",
                "options": ["1700", "1709", "1721", "1725"],
                "correct": 1,
                "explanation": "Полтавская битва — 27 июня 1709 года.",
            },
            {
                "question": "Кто возглавил Второе народное ополчение 1612 года?",
                "options": [
                    "Кузьма Минин и Дмитрий Пожарский",
                    "Иван Болотников",
                    "Степан Разин",
                    "Емельян Пугачёв",
                ],
                "correct": 0,
                "explanation": "Минин и Пожарский освободили Москву.",
            },
            {
                "question": "В каком году состоялась Куликовская битва?",
                "options": ["1240", "1380", "1480", "1552"],
                "correct": 1,
                "explanation": "Куликовская битва — 1380 год.",
            },
            {
                "question": "Какая война завершилась Брестским миром в 1918 году?",
                "options": [
                    "Русско-японская",
                    "Первая мировая",
                    "Крымская",
                    "Гражданская",
                ],
                "correct": 1,
                "explanation": "Брестский мир вывел Россию из Первой мировой войны.",
            },
            {
                "question": "Кто был первым президентом России?",
                "options": [
                    "Михаил Горбачёв",
                    "Борис Ельцин",
                    "Владимир Путин",
                    "Николай Рыжков",
                ],
                "correct": 1,
                "explanation": "Борис Ельцин, избран в 1991 году.",
            },
        ],
    },
    {
        "topic": "История России",
        "difficulty": "hard",
        "title": "История России: даты и детали",
        "questions": [
            {
                "question": "В каком году было принято Соборное уложение?",
                "options": ["1497", "1550", "1649", "1714"],
                "correct": 2,
                "explanation": "Соборное уложение царя Алексея Михайловича — 1649 год.",
            },
            {
                "question": (
                    "Кто провёл денежную реформу 1897 года "
                    "(введение золотого рубля)?"
                ),
                "options": [
                    "Пётр Столыпин",
                    "Сергей Витте",
                    "Николай Бунге",
                    "Иван Вышнеградский",
                ],
                "correct": 1,
                "explanation": "Реформу провёл министр финансов Сергей Витте.",
            },
            {
                "question": (
                    "Как назывался мирный договор, завершивший "
                    "Русско-японскую войну 1905 года?"
                ),
                "options": [
                    "Портсмутский мир",
                    "Брестский мир",
                    "Сан-Стефанский мир",
                    "Парижский мир",
                ],
                "correct": 0,
                "explanation": "Портсмутский мир 1905 года.",
            },
            {
                "question": "В каком году произошло восстание декабристов?",
                "options": ["1812", "1825", "1861", "1881"],
                "correct": 1,
                "explanation": "Восстание на Сенатской площади — 14 декабря 1825 года.",
            },
            {
                "question": (
                    "Кто возглавил Временное правительство с июля 1917 года?"
                ),
                "options": [
                    "Георгий Львов",
                    "Александр Керенский",
                    "Павел Милюков",
                    "Александр Гучков",
                ],
                "correct": 1,
                "explanation": "Александр Керенский возглавил правительство в июле 1917.",
            },
        ],
    },
    # === Программирование ===================================================
    {
        "topic": "Программирование",
        "difficulty": "easy",
        "title": "Программирование для новичков",
        "questions": [
            {
                "question": "Что такое HTML?",
                "options": [
                    "Язык разметки гипертекста",
                    "Язык программирования",
                    "База данных",
                    "Протокол передачи данных",
                ],
                "correct": 0,
                "explanation": "HTML — HyperText Markup Language.",
            },
            {
                "question": (
                    "Какая структура данных работает по принципу "
                    "«первым пришёл — первым вышел»?"
                ),
                "options": ["Стек", "Очередь", "Дерево", "Граф"],
                "correct": 1,
                "explanation": "Очередь (FIFO).",
            },
            {
                "question": "Что такое Git?",
                "options": [
                    "Система контроля версий",
                    "Текстовый редактор",
                    "Операционная система",
                    "База данных",
                ],
                "correct": 0,
                "explanation": "Git — распределённая система контроля версий.",
            },
            {
                "question": "Какой язык программирования выполняется в браузере?",
                "options": ["Python", "Java", "JavaScript", "C++"],
                "correct": 2,
                "explanation": "JavaScript выполняется в браузере.",
            },
            {
                "question": (
                    "Какое значение возвращает функция в Python, "
                    "если ничего не вернула явно?"
                ),
                "options": ["0", "None", "null", "undefined"],
                "correct": 1,
                "explanation": "В Python это None.",
            },
        ],
    },
    {
        "topic": "Программирование",
        "difficulty": "medium",
        "title": "Программирование: основы разработки",
        "questions": [
            {
                "question": "Что такое рекурсия?",
                "options": [
                    "Вызов функцией самой себя",
                    "Бесконечный цикл",
                    "Копирование массива",
                    "Сортировка данных",
                ],
                "correct": 0,
                "explanation": "Рекурсия — вызов функцией самой себя.",
            },
            {
                "question": "Какая структура данных работает по принципу LIFO?",
                "options": ["Очередь", "Стек", "Связный список", "Хеш-таблица"],
                "correct": 1,
                "explanation": "Стек (Last In — First Out).",
            },
            {
                "question": "Что означает HTTP-код 404?",
                "options": ["Ошибка сервера", "Успешно", "Не найдено", "Нет доступа"],
                "correct": 2,
                "explanation": "404 Not Found.",
            },
            {
                "question": "Какая из перечисленных баз данных является реляционной?",
                "options": ["MongoDB", "Redis", "PostgreSQL", "Neo4j"],
                "correct": 2,
                "explanation": "PostgreSQL — реляционная СУБД.",
            },
            {
                "question": "Что такое Big-O нотация?",
                "options": [
                    "Оценка сложности алгоритма",
                    "Тип данных",
                    "Формат файла",
                    "Паттерн проектирования",
                ],
                "correct": 0,
                "explanation": "Big-O описывает асимптотическую сложность.",
            },
        ],
    },
    {
        "topic": "Программирование",
        "difficulty": "hard",
        "title": "Программирование: продвинутые темы",
        "questions": [
            {
                "question": "Что такое идемпотентность операции?",
                "options": [
                    "Свойство давать одинаковый результат при повторном выполнении",
                    "Способность к параллельному выполнению",
                    "Атомарность транзакции",
                    "Возможность отмены операции",
                ],
                "correct": 0,
                "explanation": "Повторный вызов не меняет результат.",
            },
            {
                "question": "Какая сортировка в среднем имеет сложность O(n log n)?",
                "options": [
                    "Пузырьковая сортировка",
                    "Сортировка вставками",
                    "Быстрая сортировка",
                    "Сортировка выбором",
                ],
                "correct": 2,
                "explanation": "Быстрая сортировка в среднем — O(n log n).",
            },
            {
                "question": "Что такое нормализация базы данных?",
                "options": [
                    "Организация данных для устранения избыточности",
                    "Сжатие файлов БД",
                    "Шифрование данных",
                    "Резервное копирование",
                ],
                "correct": 0,
                "explanation": "Нормализация снижает избыточность и аномалии.",
            },
            {
                "question": "Что гласит CAP-теорема?",
                "options": [
                    (
                        "Из трёх свойств (согласованность, доступность, "
                        "устойчивость к разделению) можно гарантировать не более двух"
                    ),
                    "Любую задачу можно решить за полиномиальное время",
                    "Сложность алгоритма растёт экспоненциально",
                    "Кэш всегда быстрее диска",
                ],
                "correct": 0,
                "explanation": "CAP-теорема Брюэра.",
            },
            {
                "question": "Какой протокол обеспечивает шифрование трафика HTTP?",
                "options": ["FTP", "TLS", "SMTP", "UDP"],
                "correct": 1,
                "explanation": "HTTPS использует TLS.",
            },
        ],
    },
]


# --- Служебные функции -------------------------------------------------------

def _clear_quizzes() -> None:
    """Удаляет все викторины и вопросы (каскадно)."""
    conn = models.get_connection()
    try:
        conn.execute("DELETE FROM questions")
        conn.execute("DELETE FROM quizzes")
        conn.commit()
    finally:
        conn.close()


def _existing_titles() -> set[str]:
    """Множество названий уже существующих викторин."""
    return {quiz["title"] for quiz in models.get_quizzes()}


def export_json() -> Path:
    """Выгружает тестовые данные в отдельный JSON-файл."""
    grouped: dict[str, list[dict]] = {}
    for quiz in SEED_QUIZZES:
        grouped.setdefault(quiz["topic"], []).append(quiz)

    payload = {
        "description": "Тестовые данные MVP Quiz Factory",
        "topics": [
            {
                "topic": topic,
                "quizzes": [
                    {
                        "difficulty": quiz["difficulty"],
                        "title": quiz["title"],
                        "questions": quiz["questions"],
                    }
                    for quiz in quizzes
                ],
            }
            for topic, quizzes in grouped.items()
        ],
    }

    JSON_PATH.write_text(
        json.dumps(payload, ensure_ascii=False, indent=2),
        encoding="utf-8",
    )
    return JSON_PATH


def seed(reset: bool = False) -> dict:
    """Заливает тестовые данные в БД и выгружает JSON.

    Возвращает сводку: сколько викторин создано/пропущено и их id.
    """
    models.init_db()

    if reset:
        _clear_quizzes()

    existing = _existing_titles()
    created_ids: list[int] = []
    skipped = 0

    for quiz in SEED_QUIZZES:
        if quiz["title"] in existing:
            skipped += 1
            continue
        quiz_id = models.create_quiz(
            topic=quiz["topic"],
            difficulty=quiz["difficulty"],
            title=quiz["title"],
            questions=quiz["questions"],
            created_by="seed",
        )
        created_ids.append(quiz_id)

    export_json()

    return {
        "created": len(created_ids),
        "skipped": skipped,
        "ids": created_ids,
        "total_quizzes": len(SEED_QUIZZES),
        "total_questions": sum(len(q["questions"]) for q in SEED_QUIZZES),
        "json_path": str(JSON_PATH),
        "db_path": models.DB_PATH,
    }


def main() -> None:
    """Точка входа CLI."""
    parser = argparse.ArgumentParser(
        description="Заполняет БД Quiz Factory тестовыми данными."
    )
    parser.add_argument(
        "--reset",
        action="store_true",
        help="очистить существующие викторины перед заливкой",
    )
    args = parser.parse_args()

    summary = seed(reset=args.reset)

    print("Тестовые данные залиты.")
    print(f"  База данных : {summary['db_path']}")
    print(f"  JSON-файл   : {summary['json_path']}")
    print(f"  Создано     : {summary['created']} из {summary['total_quizzes']}")
    print(f"  Пропущено   : {summary['skipped']}")
    print(f"  Вопросов    : {summary['total_questions']}")
    print(f"  ID викторин : {summary['ids']}")


if __name__ == "__main__":
    main()


---

**User:**

[Tool]
{"path":"backend/seed_data.py","operation":"created","notice":"You do not need to re-read the file, as you have seen all changes Proceed with the task using these changes as the new baseline.","problems":"\n\nNew problems detected after saving the file:\nbackend/seed_data.py\n- [Flake8 Error] 36 |                 \"explanation\": \"Юпитер — крупнейшая планета Солнечной системы.\", : line too long (80 > 79 characters)\n- [Flake8 Error] 48 |                 \"explanation\": \"Луна — единственный естественный спутник Земли.\", : line too long (81 > 79 characters)\n- [Flake8 Error] 52 |                 \"options\": [\"Сириус\", \"Полярная\", \"Проксима Центавра\", \"Солнце\"], : line too long (81 > 79 characters)\n- [Flake8 Error] 60 |                 \"explanation\": \"Марс имеет красноватый цвет из-за оксида железа.\", : line too long (82 > 79 characters)\n- [Flake8 Error] 92 |                 \"question\": \"Какая планета вращается вокруг Солнца «лёжа на боку»?\", : line too long (84 > 79 characters)\n- [Flake8 Error] 106 |                 \"explanation\": \"Световой год — единица расстояния, ~9,46 трлн км.\", : line too long (83 > 79 characters)\n- [Flake8 Error] 136 |                 \"question\": \"Какой аппарат первым совершил мягкую посадку на Марс?\", : line too long (84 > 79 characters)\n- [Flake8 Error] 168 |                 \"options\": [\"30 000 км/с\", \"150 000 км/с\", \"300 000 км/с\", \"1 000 000 км/с\"], : line too long (93 > 79 characters)\n- [Flake8 Error] 212 |                 \"explanation\": \"Юрий Долгорукий, первое упоминание — 1147 год.\", : line too long (80 > 79 characters)\n- [Flake8 Error] 223 |                 \"explanation\": \"Манифест Александра II об отмене крепостного права.\", : line too long (85 > 79 characters)\n- [Flake8 Error] 239 |                 \"question\": \"Кто возглавил Второе народное ополчение 1612 года?\", : line too long (81 > 79 characters)\n- [Flake8 Error] 256 |                 \"question\": \"Какая война завершилась Брестским миром в 1918 году?\", : line too long (83 > 79 characters)\n- [Flake8 Error] 264 |                 \"explanation\": \"Брестский мир вывел Россию из Первой мировой войны.\", : line too long (85 > 79 characters)\n- [Flake8 Error] 288 |                 \"explanation\": \"Соборное уложение царя Алексея Михайловича — 1649 год.\", : line too long (88 > 79 characters)\n- [Flake8 Error] 322 |                 \"explanation\": \"Восстание на Сенатской площади — 14 декабря 1825 года.\", : line too long (88 > 79 characters)\n- [Flake8 Error] 335 |                 \"explanation\": \"Александр Керенский возглавил правительство в июле 1917.\", : line too long (90 > 79 characters)\n- [Flake8 Error] 377 |                 \"question\": \"Какой язык программирования выполняется в браузере?\", : line too long (82 > 79 characters)\n- [Flake8 Error] 410 |                 \"question\": \"Какая структура данных работает по принципу LIFO?\", : line too long (80 > 79 characters)\n- [Flake8 Error] 411 |                 \"options\": [\"Очередь\", \"Стек\", \"Связный список\", \"Хеш-таблица\"], : line too long (80 > 79 characters)\n- [Flake8 Error] 417 |                 \"options\": [\"Ошибка сервера\", \"Успешно\", \"Не найдено\", \"Нет доступа\"], : line too long (86 > 79 characters)\n- [Flake8 Error] 422 |                 \"question\": \"Какая из перечисленных баз данных является реляционной?\", : line too long (86 > 79 characters)\n- [Flake8 Error] 448 |                     \"Свойство давать одинаковый результат при повторном выполнении\", : line too long (84 > 79 characters)\n- [Flake8 Error] 457 |                 \"question\": \"Какая сортировка в среднем имеет сложность O(n log n)?\", : line too long (85 > 79 characters)\n- [Flake8 Error] 483 |                         \"устойчивость к разделению) можно гарантировать не более двух\" : line too long (86 > 79 characters)\n- [Flake8 Error] 493 |                 \"question\": \"Какой протокол обеспечивает шифрование трафика HTTP?\", : line too long (83 > 79 characters)\n- [Flake8 Error] 609 |     print(f\"  Создано     : {summary['created']} из {summary['total_quizzes']}\") : line too long (80 > 79 characters)"}
<environment_details>
# VSCode Visible Files
backend\seed_data.py

# VSCode Open Tabs
frontend/vite.config.js,frontend/src/index.css,frontend/src/App.jsx,AGENTS.md,backend/models.py,backend/ai_service.py,backend/main.py,backend/_smoke.py,backend/seed_data.py,backend/.env.example

# Current Time
Current time in ISO 8601 UTC format: 2026-12-15T16:17:11.716Z
User time zone: Europe/Moscow, UTC+3:00

# Current Mode
<slug>code</slug>
<name>💻 Code</name>
<model>default</model>
====

REMINDERS

Below is your current list of reminders for this task. Keep them updated as you progress.

| # | Content | Status |
|---|---------|--------|
| 1 | Создать скрипт seed_data.py с тестовыми данными (3 темы × 3 уровня) | In Progress |
| 2 | Запустить скрипт: залить данные в БД и выгрузить JSON | Pending |
| 3 | Проверить содержимое БД и JSON-файла | Pending |


IMPORTANT: When task status changes, remember to call the `update_todo_list` tool to update your progress.

</environment_details>

---

**Assistant:**

[Reasoning]
There are flake8 errors about line length > 79. The existing code seems to follow a strict 79-char limit. I should fix these to match the project style. There are many. Let me fix them all. It's tedious but doable. Alternatively, I could add a noqa or configure, but better to match style.

Actually, the existing code in models.py wraps at 79 chars. So I should reformat. Let me rewrite the file fixing all long lines. Many are within data strings — I'll wrap them using implicit concatenation or shorten explanations.

Let me count lines and fix each. Rather than apply_diff on 26 spots, easier to rewrite the whole file with fixed formatting. Let me carefully produce a version with all lines ≤79 chars.

Let me go through each problematic line and fix.

I'll rewrite the entire file. Let me be meticulous.

Line 36: `"explanation": "Юпитер — крупнейшая планета Солнечной системы.",` (80). Fix: split into two lines:
```
                "explanation": (
                    "Юпитер — крупнейшая планета Солнечной системы."
                ),
```
But that adds indentation. The inner string line: 20 spaces + `"Юпитер — крупнейшая планета Солнечной системы."` Let me count: 20 spaces + 45 chars string? "Юпитер — крупнейшая планета Солнечной системы." Let me count characters: Юпитер(6) space(1) —(1) space(1) крупнейшая(10) space(1) планета(7) space(1) Солнечной(9) space(1) системы.(8) = 6+1+1+1+10+1+7+1+9+1+8 = 46. Plus quotes = 48. Plus 20 indent = 68. OK fine.

Actually simpler: just shorten explanations to fit. But some are questions/options. Let me wrap with parentheses consistently.

Hmm, this is a lot of edits. Given the file is new, I'll rewrite it entirely with careful wrapping. Let me do that.

Let me plan formatting for the data section. I'll keep options arrays wrapped when too long.

Let me rewrite. I'll target max 79 columns.

Let me write each entry.

I'll be careful. Let me compose the whole file.

For long string literals, wrap:
```
                "explanation": (
                    "Юпитер — крупнейшая планета Солнечной системы."
                ),
```

For long option arrays:
```
                "options": [
                    "Сириус",
                    "Полярная",
                    "Проксима Центавра",
                    "Солнце",
                ],
```

Let me now write the full file.

Let me carefully handle each flagged line:

1. L36 explanation Юпитер → wrap.
2. L48 explanation Луна (81) → wrap.
3. L52 options Сириус (81) → multi-line.
4. L60 explanation Марс (82) → wrap.
5. L92 question планета лёжа (84) → wrap.
6. L106 explanation световой год (83) → wrap.
7. L136 question аппарат Марс (84) → wrap.
8. L168 options скорость света (93) → multi-line.
9. L212 explanation Юрий Долгорукий (80) → wrap.
10. L223 explanation Манифест (85) → wrap.
11. L239 question Второе ополчение (81) → wrap.
12. L256 question Брестский мир (83) → wrap.
13. L264 explanation Брестский мир (85) → wrap.
14. L288 explanation Соборное уложение (88) → wrap.
15. L322 explanation Восстание (88) → wrap.
16. L335 explanation Керенский (90) → wrap.
17. L377 question язык в браузере (82) → wrap.
18. L410 question LIFO (80) → wrap.
19. L411 options LIFO (80) → multi-line.
20. L417 options 404 (86) → multi-line.
21. L422 question реляционная (86) → wrap.
22. L448 "Свойство давать..." (84) → wrap (already inside list; make it a parenthesized concat? it's an element in options list). Wrap: 
```
                "options": [
                    (
                        "Свойство давать одинаковый результат "
                        "при повторном выполнении"
                    ),
                    ...
```
23. L457 question O(n log n) (85) → wrap.
24. L483 CAP string (86) → wrap.
25. L493 question шифрование (83) → wrap.
26. L609 print Создано (80) → wrap/split.

OK. Let me just rewrite the whole file with these fixes.

I'll produce final content.

Let me carefully write it.

Actually, since there are so many, rewriting is cleanest. Let me do it.
Many lines exceed the project's 79-char limit. I'll rewrite the file with compliant wrapping.


[Tool Use: write_to_file]
Path: backend/seed_data.py
Content: """Тестовые данные для MVP Quiz Factory.

Скрипт заполняет базу данных 9 викторинами (3 популярные темы × 3 уровня
сложности) и выгружает те же данные в отдельный JSON-файл.

Запуск из папки backend/:
    python seed_data.py            # добавить отсутствующие викторины
    python seed_data.py --reset    # очистить викторины и залить заново
"""

import argparse
import json
from pathlib import Path

import models

_BASE_DIR = Path(__file__).resolve().parent
JSON_PATH = _BASE_DIR / "seed_data.json"


# --- Данные ------------------------------------------------------------------
# Три популярные темы: Космос, История России, Программирование.
# По каждой теме — три викторины разной сложности (easy / medium / hard).

SEED_QUIZZES: list[dict] = [
    # === Космос =============================================================
    {
        "topic": "Космос",
        "difficulty": "easy",
        "title": "Космос для начинающих",
        "questions": [
            {
                "question": "Какая планета Солнечной системы самая большая?",
                "options": ["Сатурн", "Юпитер", "Нептун", "Земля"],
                "correct": 1,
                "explanation": (
                    "Юпитер — крупнейшая планета Солнечной системы."
                ),
            },
            {
                "question": "Сколько планет в Солнечной системе?",
                "options": ["8", "9", "7", "10"],
                "correct": 0,
                "explanation": "С 2006 года официально 8 планет.",
            },
            {
                "question": "Как называется естественный спутник Земли?",
                "options": ["Титан", "Фобос", "Луна", "Европа"],
                "correct": 2,
                "explanation": (
                    "Луна — единственный естественный спутник Земли."
                ),
            },
            {
                "question": "Какая звезда ближайшая к Земле?",
                "options": [
                    "Сириус",
                    "Полярная",
                    "Проксима Центавра",
                    "Солнце",
                ],
                "correct": 3,
                "explanation": "Солнце — ближайшая к Земле звезда.",
            },
            {
                "question": "Какую планету называют «красной планетой»?",
                "options": ["Венера", "Марс", "Меркурий", "Юпитер"],
                "correct": 1,
                "explanation": (
                    "Марс имеет красноватый цвет из-за оксида железа."
                ),
            },
        ],
    },
    {
        "topic": "Космос",
        "difficulty": "medium",
        "title": "Космос: средний уровень",
        "questions": [
            {
                "question": "Кто первым вышел в открытый космос?",
                "options": [
                    "Юрий Гагарин",
                    "Алексей Леонов",
                    "Нил Армстронг",
                    "Базз Олдрин",
                ],
                "correct": 1,
                "explanation": "Алексей Леонов — 18 марта 1965 года.",
            },
            {
                "question": "Как называется наша галактика?",
                "options": [
                    "Андромеда",
                    "Треугольник",
                    "Млечный Путь",
                    "Большое Магелланово Облако",
                ],
                "correct": 2,
                "explanation": "Наша галактика — Млечный Путь.",
            },
            {
                "question": (
                    "Какая планета вращается вокруг Солнца «лёжа на боку»?"
                ),
                "options": ["Уран", "Венера", "Нептун", "Марс"],
                "correct": 0,
                "explanation": "Наклон оси Урана около 98°.",
            },
            {
                "question": "Что такое световой год?",
                "options": [
                    "Время, за которое свет доходит до Земли",
                    "Расстояние, которое свет проходит за год",
                    "Период обращения Земли вокруг Солнца",
                    "Единица измерения яркости звезды",
                ],
                "correct": 1,
                "explanation": (
                    "Световой год — единица расстояния, ~9,46 трлн км."
                ),
            },
            {
                "question": "Какой газ преобладает в атмосфере Венеры?",
                "options": ["Кислород", "Азот", "Углекислый газ", "Водород"],
                "correct": 2,
                "explanation": "Атмосфера Венеры на ~96% состоит из CO₂.",
            },
        ],
    },
    {
        "topic": "Космос",
        "difficulty": "hard",
        "title": "Космос: для знатоков",
        "questions": [
            {
                "question": (
                    "Как называется теория происхождения Вселенной "
                    "из сверхплотного состояния?"
                ),
                "options": [
                    "Теория стационарного состояния",
                    "Большой взрыв",
                    "Теория струн",
                    "Гипотеза панспермии",
                ],
                "correct": 1,
                "explanation": "Теория Большого взрыва.",
            },
            {
                "question": (
                    "Какой аппарат первым совершил мягкую посадку на Марс?"
                ),
                "options": ["Марс-3", "Viking 1", "Curiosity", "Perseverance"],
                "correct": 0,
                "explanation": "Советский «Марс-3» в 1971 году.",
            },
            {
                "question": "Что такое горизонт событий чёрной дыры?",
                "options": [
                    "Поверхность чёрной дыры",
                    "Граница, за которой ничего не может вернуться",
                    "Центр чёрной дыры",
                    "Зона аккреционного диска",
                ],
                "correct": 1,
                "explanation": "Граница невозврата, включая свет.",
            },
            {
                "question": (
                    "Как называется увеличение длины волны света "
                    "от удаляющихся объектов?"
                ),
                "options": [
                    "Красное смещение",
                    "Синее смещение",
                    "Реликтовое излучение",
                    "Аберрация света",
                ],
                "correct": 0,
                "explanation": "Красное смещение (эффект Доплера).",
            },
            {
                "question": "Какова примерная скорость света в вакууме?",
                "options": [
                    "30 000 км/с",
                    "150 000 км/с",
                    "300 000 км/с",
                    "1 000 000 км/с",
                ],
                "correct": 2,
                "explanation": (
                    "≈299 792 км/с, округлённо 300 000 км/с."
                ),
            },
        ],
    },
    # === История России =====================================================
    {
        "topic": "История России",
        "difficulty": "easy",
        "title": "История России: основы",
        "questions": [
            {
                "question": "В каком году произошло Крещение Руси?",
                "options": ["862", "988", "1054", "1147"],
                "correct": 1,
                "explanation": (
                    "Крещение Руси при князе Владимире — 988 год."
                ),
            },
            {
                "question": "Кто был первым царём всея Руси?",
                "options": [
                    "Пётр I",
                    "Иван IV Грозный",
                    "Иван III",
                    "Борис Годунов",
                ],
                "correct": 1,
                "explanation": "Иван IV венчался на царство в 1547 году.",
            },
            {
                "question": "В каком году был основан Санкт-Петербург?",
                "options": ["1703", "1712", "1721", "1699"],
                "correct": 0,
                "explanation": "Город основан Петром I в 1703 году.",
            },
            {
                "question": "Кто считается основателем Москвы?",
                "options": [
                    "Владимир Мономах",
                    "Юрий Долгорукий",
                    "Андрей Боголюбский",
                    "Иван Калита",
                ],
                "correct": 1,
                "explanation": (
                    "Юрий Долгорукий, первое упоминание — 1147 год."
                ),
            },
            {
                "question": "Какое событие произошло в 1861 году?",
                "options": [
                    "Отмена крепостного права",
                    "Отечественная война",
                    "Восстание декабристов",
                    "Основание Москвы",
                ],
                "correct": 0,
                "explanation": (
                    "Манифест Александра II об отмене крепостного права."
                ),
            },
        ],
    },
    {
        "topic": "История России",
        "difficulty": "medium",
        "title": "История России: ключевые события",
        "questions": [
            {
                "question": "В каком году произошла Полтавская битва?",
                "options": ["1700", "1709", "1721", "1725"],
                "correct": 1,
                "explanation": "Полтавская битва — 27 июня 1709 года.",
            },
            {
                "question": (
                    "Кто возглавил Второе народное ополчение 1612 года?"
                ),
                "options": [
                    "Кузьма Минин и Дмитрий Пожарский",
                    "Иван Болотников",
                    "Степан Разин",
                    "Емельян Пугачёв",
                ],
                "correct": 0,
                "explanation": "Минин и Пожарский освободили Москву.",
            },
            {
                "question": "В каком году состоялась Куликовская битва?",
                "options": ["1240", "1380", "1480", "1552"],
                "correct": 1,
                "explanation": "Куликовская битва — 1380 год.",
            },
            {
                "question": (
                    "Какая война завершилась Брестским миром в 1918 году?"
                ),
                "options": [
                    "Русско-японская",
                    "Первая мировая",
                    "Крымская",
                    "Гражданская",
                ],
                "correct": 1,
                "explanation": (
                    "Брестский мир вывел Россию из Первой мировой войны."
                ),
            },
            {
                "question": "Кто был первым президентом России?",
                "options": [
                    "Михаил Горбачёв",
                    "Борис Ельцин",
                    "Владимир Путин",
                    "Николай Рыжков",
                ],
                "correct": 1,
                "explanation": "Борис Ельцин, избран в 1991 году.",
            },
        ],
    },
    {
        "topic": "История России",
        "difficulty": "hard",
        "title": "История России: даты и детали",
        "questions": [
            {
                "question": "В каком году было принято Соборное уложение?",
                "options": ["1497", "1550", "1649", "1714"],
                "correct": 2,
                "explanation": (
                    "Соборное уложение царя Алексея Михайловича — 1649 год."
                ),
            },
            {
                "question": (
                    "Кто провёл денежную реформу 1897 года "
                    "(введение золотого рубля)?"
                ),
                "options": [
                    "Пётр Столыпин",
                    "Сергей Витте",
                    "Николай Бунге",
                    "Иван Вышнеградский",
                ],
                "correct": 1,
                "explanation": (
                    "Реформу провёл министр финансов Сергей Витте."
                ),
            },
            {
                "question": (
                    "Как назывался мирный договор, завершивший "
                    "Русско-японскую войну 1905 года?"
                ),
                "options": [
                    "Портсмутский мир",
                    "Брестский мир",
                    "Сан-Стефанский мир",
                    "Парижский мир",
                ],
                "correct": 0,
                "explanation": "Портсмутский мир 1905 года.",
            },
            {
                "question": "В каком году произошло восстание декабристов?",
                "options": ["1812", "1825", "1861", "1881"],
                "correct": 1,
                "explanation": (
                    "Восстание на Сенатской площади — 14 декабря 1825 года."
                ),
            },
            {
                "question": (
                    "Кто возглавил Временное правительство с июля 1917 года?"
                ),
                "options": [
                    "Георгий Львов",
                    "Александр Керенский",
                    "Павел Милюков",
                    "Александр Гучков",
                ],
                "correct": 1,
                "explanation": (
                    "Александр Керенский возглавил правительство в 1917."
                ),
            },
        ],
    },
    # === Программирование ===================================================
    {
        "topic": "Программирование",
        "difficulty": "easy",
        "title": "Программирование для новичков",
        "questions": [
            {
                "question": "Что такое HTML?",
                "options": [
                    "Язык разметки гипертекста",
                    "Язык программирования",
                    "База данных",
                    "Протокол передачи данных",
                ],
                "correct": 0,
                "explanation": "HTML — HyperText Markup Language.",
            },
            {
                "question": (
                    "Какая структура данных работает по принципу "
                    "«первым пришёл — первым вышел»?"
                ),
                "options": ["Стек", "Очередь", "Дерево", "Граф"],
                "correct": 1,
                "explanation": "Очередь (FIFO).",
            },
            {
                "question": "Что такое Git?",
                "options": [
                    "Система контроля версий",
                    "Текстовый редактор",
                    "Операционная система",
                    "База данных",
                ],
                "correct": 0,
                "explanation": (
                    "Git — распределённая система контроля версий."
                ),
            },
            {
                "question": (
                    "Какой язык программирования выполняется в браузере?"
                ),
                "options": ["Python", "Java", "JavaScript", "C++"],
                "correct": 2,
                "explanation": "JavaScript выполняется в браузере.",
            },
            {
                "question": (
                    "Какое значение возвращает функция в Python, "
                    "если ничего не вернула явно?"
                ),
                "options": ["0", "None", "null", "undefined"],
                "correct": 1,
                "explanation": "В Python это None.",
            },
        ],
    },
    {
        "topic": "Программирование",
        "difficulty": "medium",
        "title": "Программирование: основы разработки",
        "questions": [
            {
                "question": "Что такое рекурсия?",
                "options": [
                    "Вызов функцией самой себя",
                    "Бесконечный цикл",
                    "Копирование массива",
                    "Сортировка данных",
                ],
                "correct": 0,
                "explanation": "Рекурсия — вызов функцией самой себя.",
            },
            {
                "question": (
                    "Какая структура данных работает по принципу LIFO?"
                ),
                "options": [
                    "Очередь",
                    "Стек",
                    "Связный список",
                    "Хеш-таблица",
                ],
                "correct": 1,
                "explanation": "Стек (Last In — First Out).",
            },
            {
                "question": "Что означает HTTP-код 404?",
                "options": [
                    "Ошибка сервера",
                    "Успешно",
                    "Не найдено",
                    "Нет доступа",
                ],
                "correct": 2,
                "explanation": "404 Not Found.",
            },
            {
                "question": (
                    "Какая из перечисленных баз данных является реляционной?"
                ),
                "options": ["MongoDB", "Redis", "PostgreSQL", "Neo4j"],
                "correct": 2,
                "explanation": "PostgreSQL — реляционная СУБД.",
            },
            {
                "question": "Что такое Big-O нотация?",
                "options": [
                    "Оценка сложности алгоритма",
                    "Тип данных",
                    "Формат файла",
                    "Паттерн проектирования",
                ],
                "correct": 0,
                "explanation": "Big-O описывает асимптотическую сложность.",
            },
        ],
    },
    {
        "topic": "Программирование",
        "difficulty": "hard",
        "title": "Программирование: продвинутые темы",
        "questions": [
            {
                "question": "Что такое идемпотентность операции?",
                "options": [
                    (
                        "Свойство давать одинаковый результат "
                        "при повторном выполнении"
                    ),
                    "Способность к параллельному выполнению",
                    "Атомарность транзакции",
                    "Возможность отмены операции",
                ],
                "correct": 0,
                "explanation": "Повторный вызов не меняет результат.",
            },
            {
                "question": (
                    "Какая сортировка в среднем имеет сложность O(n log n)?"
                ),
                "options": [
                    "Пузырьковая сортировка",
                    "Сортировка вставками",
                    "Быстрая сортировка",
                    "Сортировка выбором",
                ],
                "correct": 2,
                "explanation": "Быстрая сортировка в среднем — O(n log n).",
            },
            {
                "question": "Что такое нормализация базы данных?",
                "options": [
                    "Организация данных для устранения избыточности",
                    "Сжатие файлов БД",
                    "Шифрование данных",
                    "Резервное копирование",
                ],
                "correct": 0,
                "explanation": (
                    "Нормализация снижает избыточность и аномалии."
                ),
            },
            {
                "question": "Что гласит CAP-теорема?",
                "options": [
                    (
                        "Из трёх свойств (согласованность, доступность, "
                        "устойчивость к разделению) можно гарантировать "
                        "не более двух"
                    ),
                    "Любую задачу можно решить за полиномиальное время",
                    "Сложность алгоритма растёт экспоненциально",
                    "Кэш всегда быстрее диска",
                ],
                "correct": 0,
                "explanation": "CAP-теорема Брюэра.",
            },
            {
                "question": (
                    "Какой протокол обеспечивает шифрование трафика HTTP?"
                ),
                "options": ["FTP", "TLS", "SMTP", "UDP"],
                "correct": 1,
                "explanation": "HTTPS использует TLS.",
            },
        ],
    },
]


# --- Служебные функции -------------------------------------------------------

def _clear_quizzes() -> None:
    """Удаляет все викторины и вопросы (каскадно)."""
    conn = models.get_connection()
    try:
        conn.execute("DELETE FROM questions")
        conn.execute("DELETE FROM quizzes")
        conn.commit()
    finally:
        conn.close()


def _existing_titles() -> set[str]:
    """Множество названий уже существующих викторин."""
    return {quiz["title"] for quiz in models.get_quizzes()}


def export_json() -> Path:
    """Выгружает тестовые данные в отдельный JSON-файл."""
    grouped: dict[str, list[dict]] = {}
    for quiz in SEED_QUIZZES:
        grouped.setdefault(quiz["topic"], []).append(quiz)

    payload = {
        "description": "Тестовые данные MVP Quiz Factory",
        "topics": [
            {
                "topic": topic,
                "quizzes": [
                    {
                        "difficulty": quiz["difficulty"],
                        "title": quiz["title"],
                        "questions": quiz["questions"],
                    }
                    for quiz in quizzes
                ],
            }
            for topic, quizzes in grouped.items()
        ],
    }

    JSON_PATH.write_text(
        json.dumps(payload, ensure_ascii=False, indent=2),
        encoding="utf-8",
    )
    return JSON_PATH


def seed(reset: bool = False) -> dict:
    """Заливает тестовые данные в БД и выгружает JSON.

    Возвращает сводку: сколько викторин создано/пропущено и их id.
    """
    models.init_db()

    if reset:
        _clear_quizzes()

    existing = _existing_titles()
    created_ids: list[int] = []
    skipped = 0

    for quiz in SEED_QUIZZES:
        if quiz["title"] in existing:
            skipped += 1
            continue
        quiz_id = models.create_quiz(
            topic=quiz["topic"],
            difficulty=quiz["difficulty"],
            title=quiz["title"],
            questions=quiz["questions"],
            created_by="seed",
        )
        created_ids.append(quiz_id)

    export_json()

    return {
        "created": len(created_ids),
        "skipped": skipped,
        "ids": created_ids,
        "total_quizzes": len(SEED_QUIZZES),
        "total_questions": sum(
            len(q["questions"]) for q in SEED_QUIZZES
        ),
        "json_path": str(JSON_PATH),
        "db_path": models.DB_PATH,
    }


def main() -> None:
    """Точка входа CLI."""
    parser = argparse.ArgumentParser(
        description="Заполняет БД Quiz Factory тестовыми данными."
    )
    parser.add_argument(
        "--reset",
        action="store_true",
        help="очистить существующие викторины перед заливкой",
    )
    args = parser.parse_args()

    summary = seed(reset=args.reset)

    print("Тестовые данные залиты.")
    print(f"  База данных : {summary['db_path']}")
    print(f"  JSON-файл   : {summary['json_path']}")
    print(
        f"  Создано     : {summary['created']} "
        f"из {summary['total_quizzes']}"
    )
    print(f"  Пропущено   : {summary['skipped']}")
    print(f"  Вопросов    : {summary['total_questions']}")
    print(f"  ID викторин : {summary['ids']}")


if __name__ == "__main__":
    main()


---

**User:**

[Tool]
{"path":"backend/seed_data.py","operation":"modified","notice":"You do not need to re-read the file, as you have seen all changes Proceed with the task using these changes as the new baseline."}
<environment_details>
# VSCode Visible Files
backend\seed_data.py

# VSCode Open Tabs
frontend/vite.config.js,frontend/src/index.css,frontend/src/App.jsx,AGENTS.md,backend/models.py,backend/ai_service.py,backend/main.py,backend/_smoke.py,backend/seed_data.py,backend/.env.example

# Current Time
Current time in ISO 8601 UTC format: 2026-12-15T16:17:49.939Z
User time zone: Europe/Moscow, UTC+3:00

# Current Mode
<slug>code</slug>
<name>💻 Code</name>
<model>default</model>
====

REMINDERS

Below is your current list of reminders for this task. Keep them updated as you progress.

| # | Content | Status |
|---|---------|--------|
| 1 | Создать скрипт seed_data.py с тестовыми данными (3 темы × 3 уровня) | In Progress |
| 2 | Запустить скрипт: залить данные в БД и выгрузить JSON | Pending |
| 3 | Проверить содержимое БД и JSON-файла | Pending |


IMPORTANT: When task status changes, remember to call the `update_todo_list` tool to update your progress.

</environment_details>

---

**Assistant:**

[Reasoning]
No more flake8 problems. Now let me run the script. Need Python available. Let me run `python seed_data.py` from backend directory. Since I can't cd, I pass cwd.

Let me run it.
No lint errors. Now I'll run the seed script from the `backend/` directory.


[Tool Use: execute_command]
Command: python seed_data.py
Cwd: backend

---

**User:**

[Tool]
Command executed in terminal within working directory 'c:/Dev/quiz-factory/backend'. Exit code: 0
Output:
�������� ������ ������.
  ���� ������ : C:\Dev\quiz-factory\backend\quiz.db
  JSON-����   : C:\Dev\quiz-factory\backend\seed_data.json
  �������     : 9 �� 9
  ���������   : 0
  ��������    : 45
  ID �������� : [1, 2, 3, 4, 5, 6, 7, 8, 9]

<environment_details>
# VSCode Visible Files
backend\seed_data.py

# VSCode Open Tabs
frontend/vite.config.js,frontend/src/index.css,frontend/src/App.jsx,AGENTS.md,backend/models.py,backend/ai_service.py,backend/main.py,backend/_smoke.py,backend/seed_data.py,backend/.env.example

# Current Time
Current time in ISO 8601 UTC format: 2026-12-15T16:17:57.838Z
User time zone: Europe/Moscow, UTC+3:00

# Current Mode
<slug>code</slug>
<name>💻 Code</name>
<model>default</model>
====

REMINDERS

Below is your current list of reminders for this task. Keep them updated as you progress.

| # | Content | Status |
|---|---------|--------|
| 1 | Создать скрипт seed_data.py с тестовыми данными (3 темы × 3 уровня) | In Progress |
| 2 | Запустить скрипт: залить данные в БД и выгрузить JSON | Pending |
| 3 | Проверить содержимое БД и JSON-файла | Pending |


IMPORTANT: When task status changes, remember to call the `update_todo_list` tool to update your progress.

</environment_details>

---

**Assistant:**

[Reasoning]
The script ran successfully (console output is garbled due to cp1251 encoding, but exit code 0 and IDs 1..9, 45 questions). DB and JSON created.

Now let me verify the DB contents and JSON file. Let me run a quick verification query and read the JSON file.

Let me update todos and verify. I'll run a python one-liner to print quizzes from DB, and read the JSON.

For reading DB, use python with sqlite3. Let me do:
`python -c "import sqlite3,json; ..."`. But output encoding might garble. Let me instead write to a temp and read. Actually reading the JSON file with read_file will show content. And I can query the DB via a python script that prints counts.

Let me do both: read seed_data.json and run a verification command.

Let me update the todo list first, then run verification.

Actually I can do verification in one execute_command that queries DB and prints, plus read_file the JSON. Let me do parallel: read_file seed_data.json and execute_command for DB check.

For the DB check, to avoid encoding issues, I'll set PYTHONIOENCODING=utf-8. In cmd: `set PYTHONIOENCODING=utf-8 && python -c "..."`. Let me use that.

Let me construct a check that lists topic/difficulty/title and question counts, plus verify user_level default.
Script executed successfully (9 quizzes, 45 questions, IDs 1–9). Now I'll verify the database contents and the exported JSON.


[Tool Use: execute_command]
Command: set PYTHONIOENCODING=utf-8 && python -c "import sqlite3; c=sqlite3.connect('quiz.db'); c.row_factory=sqlite3.Row; [print(r['id'], r['topic'], '|', r['difficulty'], '|', r['title'], '| Q:', n) for r in c.execute('SELECT q.id, q.topic, q.difficulty, q.title, COUNT(qu.id) AS n FROM quizzes q LEFT JOIN questions qu ON qu.quiz_id=q.id GROUP BY q.id ORDER BY q.id').fetchall()]; print('total quizzes:', c.execute('SELECT COUNT(*) FROM quizzes').fetchone()[0]); print('total questions:', c.execute('SELECT COUNT(*) FROM questions').fetchone()[0]); print('level:', c.execute('SELECT level FROM user_level WHERE user_id=1').fetchone()[0])"
Cwd: backend
[Tool Use: read_file]
Path: backend/seed_data.json
Mode: slice
Offset: 1
Limit: 60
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
Command executed in terminal within working directory 'c:/Dev/quiz-factory/backend'. Command execution was not successful, inspect the cause and adjust as needed.
Exit code: 1
Output:
Traceback (most recent call last):
  File "<string>", line 1, in <module>
    import sqlite3; c=sqlite3.connect('quiz.db'); c.row_factory=sqlite3.Row; [print(r['id'], r['topic'], '|', r['difficulty'], '|', r['title'], '| Q:', n) for r in c.execute('SELECT q.id, q.topic, q.difficulty, q.title, COUNT(qu.id) AS n FROM quizzes q LEFT JOIN questions qu ON qu.quiz_id=q.id GROUP BY q.id ORDER BY q.id').fetchall()]; print('total quizzes:', c.execute('SELECT COUNT(*) FROM quizzes').fetchone()[0]); print('total questions:', c.execute('SELECT COUNT(*) FROM questions').fetchone()[0]); print('level:', c.execute('SELECT level FROM user_level WHERE user_id=1').fetchone()[0])
                                                                                                                                                        ^
NameError: name 'n' is not defined

[Tool]
File: backend/seed_data.json
IMPORTANT: File content truncated.
	Status: Showing lines 1-60 of 569 total lines.
	To read more: Use the read_file tool with offset=61 and limit=60.
	
	 1 | {
 2 |   "description": "Тестовые данные MVP Quiz Factory",
 3 |   "topics": [
 4 |     {
 5 |       "topic": "Космос",
 6 |       "quizzes": [
 7 |         {
 8 |           "difficulty": "easy",
 9 |           "title": "Космос для начинающих",
10 |           "questions": [
11 |             {
12 |               "question": "Какая планета Солнечной системы самая большая?",
13 |               "options": [
14 |                 "Сатурн",
15 |                 "Юпитер",
16 |                 "Нептун",
17 |                 "Земля"
18 |               ],
19 |               "correct": 1,
20 |               "explanation": "Юпитер — крупнейшая планета Солнечной системы."
21 |             },
22 |             {
23 |               "question": "Сколько планет в Солнечной системе?",
24 |               "options": [
25 |                 "8",
26 |                 "9",
27 |                 "7",
28 |                 "10"
29 |               ],
30 |               "correct": 0,
31 |               "explanation": "С 2006 года официально 8 планет."
32 |             },
33 |             {
34 |               "question": "Как называется естественный спутник Земли?",
35 |               "options": [
36 |                 "Титан",
37 |                 "Фобос",
38 |                 "Луна",
39 |                 "Европа"
40 |               ],
41 |               "correct": 2,
42 |               "explanation": "Луна — единственный естественный спутник Земли."
43 |             },
44 |             {
45 |               "question": "Какая звезда ближайшая к Земле?",
46 |               "options": [
47 |                 "Сириус",
48 |                 "Полярная",
49 |                 "Проксима Центавра",
50 |                 "Солнце"
51 |               ],
52 |               "correct": 3,
53 |               "explanation": "Солнце — ближайшая к Земле звезда."
54 |             },
55 |             {
56 |               "question": "Какую планету называют «красной планетой»?",
57 |               "options": [
58 |                 "Венера",
59 |                 "Марс",
60 |                 "Меркурий",
<environment_details>
# VSCode Visible Files
backend\seed_data.py

# VSCode Open Tabs
frontend/vite.config.js,frontend/src/index.css,frontend/src/App.jsx,AGENTS.md,backend/models.py,backend/ai_service.py,backend/main.py,backend/_smoke.py,backend/seed_data.py,backend/.env.example

# Current Time
Current time in ISO 8601 UTC format: 2026-12-15T16:18:08.389Z
User time zone: Europe/Moscow, UTC+3:00

# Current Mode
<slug>code</slug>
<name>💻 Code</name>
<model>default</model>
====

REMINDERS

Below is your current list of reminders for this task. Keep them updated as you progress.

| # | Content | Status |
|---|---------|--------|
| 1 | Создать скрипт seed_data.py с тестовыми данными (3 темы × 3 уровня) | In Progress |
| 2 | Запустить скрипт: залить данные в БД и выгрузить JSON | Pending |
| 3 | Проверить содержимое БД и JSON-файла | Pending |


IMPORTANT: When task status changes, remember to call the `update_todo_list` tool to update your progress.

</environment_details>

---

**Assistant:**

[Reasoning]
The JSON file looks correct. The DB verification command failed because of the list comprehension `n` referencing issue (I referenced `n` but alias is in SQL only). Let me fix: use `r['n']`. Let me rerun the verification.

Let me write a small proper script inline. Use `python -c` with a loop instead of comprehension.

Command:
`set PYTHONIOENCODING=utf-8 && python -c "import sqlite3; c=sqlite3.connect('quiz.db'); c.row_factory=sqlite3.Row; rows=c.execute('SELECT q.id, q.topic, q.difficulty, q.title, COUNT(qu.id) AS n FROM quizzes q LEFT JOIN questions qu ON qu.quiz_id=q.id GROUP BY q.id ORDER BY q.id').fetchall(); [print(r['id'], r['topic'], '|', r['difficulty'], '|', r['title'], '| Q:', r['n']) for r in rows]; print('total quizzes:', c.execute('SELECT COUNT(*) FROM quizzes').fetchone()[0]); print('total questions:', c.execute('SELECT COUNT(*) FROM questions').fetchone()[0]); print('level:', c.execute('SELECT level FROM user_level WHERE user_id=1').fetchone()[0])"`

Fix `n` → `r['n']`.
The JSON export is correct. I'll fix the verification query (the column alias reference) and rerun it.


[Tool Use: execute_command]
Command: set PYTHONIOENCODING=utf-8 && python -c "import sqlite3; c=sqlite3.connect('quiz.db'); c.row_factory=sqlite3.Row; rows=c.execute('SELECT q.id, q.topic, q.difficulty, q.title, COUNT(qu.id) AS n FROM quizzes q LEFT JOIN questions qu ON qu.quiz_id=q.id GROUP BY q.id ORDER BY q.id').fetchall(); [print(r['id'], r['topic'], '|', r['difficulty'], '|', r['title'], '| Q:', r['n']) for r in rows]; print('total quizzes:', c.execute('SELECT COUNT(*) FROM quizzes').fetchone()[0]); print('total questions:', c.execute('SELECT COUNT(*) FROM questions').fetchone()[0]); print('level:', c.execute('SELECT level FROM user_level WHERE user_id=1').fetchone()[0])"
Cwd: backend

---

**User:**

[Tool]
Command executed in terminal within working directory 'c:/Dev/quiz-factory/backend'. Exit code: 0
Output:
1 Космос | easy | Космос для начинающих | Q: 5
2 Космос | medium | Космос: средний уровень | Q: 5
3 Космос | hard | Космос: для знатоков | Q: 5
4 История России | easy | История России: основы | Q: 5
5 История России | medium | История России: ключевые события | Q: 5
6 История России | hard | История России: даты и детали | Q: 5
7 Программирование | easy | Программирование для новичков | Q: 5
8 Программирование | medium | Программирование: основы разработки | Q: 5
9 Программирование | hard | Программирование: продвинутые темы | Q: 5
total quizzes: 9
total questions: 45
level: 3

<environment_details>
# VSCode Visible Files
backend\seed_data.py

# VSCode Open Tabs
frontend/vite.config.js,frontend/src/index.css,frontend/src/App.jsx,AGENTS.md,backend/models.py,backend/ai_service.py,backend/main.py,backend/_smoke.py,backend/seed_data.py,backend/.env.example

# Current Time
Current time in ISO 8601 UTC format: 2026-12-15T16:18:34.187Z
User time zone: Europe/Moscow, UTC+3:00

# Current Mode
<slug>code</slug>
<name>💻 Code</name>
<model>default</model>
====

REMINDERS

Below is your current list of reminders for this task. Keep them updated as you progress.

| # | Content | Status |
|---|---------|--------|
| 1 | Создать скрипт seed_data.py с тестовыми данными (3 темы × 3 уровня) | In Progress |
| 2 | Запустить скрипт: залить данные в БД и выгрузить JSON | Pending |
| 3 | Проверить содержимое БД и JSON-файла | Pending |


IMPORTANT: When task status changes, remember to call the `update_todo_list` tool to update your progress.

</environment_details>

---

**Assistant:**

[Reasoning]
Everything verified:
- 9 quizzes across 3 topics × 3 difficulties
- 45 questions total (5 each)
- user_level default = 3
- JSON file created

Let me also verify the JSON file total lines / that it's valid. It's 569 lines. Good.

Let me update the todo list and complete.

Let me confirm the files: backend/quiz.db created, backend/seed_data.json created, backend/seed_data.py created.

Let me mark todos completed and attempt_completion.
All data verified: 9 quizzes (3 topics × 3 difficulties), 45 questions, default level 3.


[Tool Use: update_todo_list]
Todos: [x] Создать скрипт seed_data.py с тестовыми данными (3 темы × 3 уровня)
[x] Запустить скрипт: залить данные в БД и выгрузить JSON
[x] Проверить содержимое БД и JSON-файла

---

**User:**

[Tool]
Todo list updated successfully.
<environment_details>
# VSCode Visible Files
backend\seed_data.py

# VSCode Open Tabs
frontend/vite.config.js,frontend/src/index.css,frontend/src/App.jsx,AGENTS.md,backend/models.py,backend/ai_service.py,backend/main.py,backend/_smoke.py,backend/seed_data.py,backend/.env.example

# Current Time
Current time in ISO 8601 UTC format: 2026-12-15T16:18:39.066Z
User time zone: Europe/Moscow, UTC+3:00

# Current Mode
<slug>code</slug>
<name>💻 Code</name>
<model>default</model>
====

REMINDERS

Below is your current list of reminders for this task. Keep them updated as you progress.

| # | Content | Status |
|---|---------|--------|
| 1 | Создать скрипт seed_data.py с тестовыми данными (3 темы × 3 уровня) | Completed |
| 2 | Запустить скрипт: залить данные в БД и выгрузить JSON | Completed |
| 3 | Проверить содержимое БД и JSON-файла | Completed |


IMPORTANT: When task status changes, remember to call the `update_todo_list` tool to update your progress.

</environment_details>

---

**Assistant:**




[Tool Use: attempt_completion]
Result: Тестовые данные для MVP сгенерированы и загружены.

## Что сделано

Создан скрипт [`seed_data.py`](backend/seed_data.py:1) — он заполняет БД и выгружает те же данные в отдельный JSON-файл.

**3 популярные темы × 3 уровня сложности = 9 викторин, по 5 вопросов в каждой (45 вопросов):**

| id | Тема | Сложность | Викторина |
|----|------|-----------|-----------|
| 1 | Космос | easy | Космос для начинающих |
| 2 | Космос | medium | Космос: средний уровень |
| 3 | Космос | hard | Космос: для знатоков |
| 4 | История России | easy | История России: основы |
| 5 | История России | medium | История России: ключевые события |
| 6 | История России | hard | История России: даты и детали |
| 7 | Программирование | easy | Программирование для новичков |
| 8 | Программирование | medium | Программирование: основы разработки |
| 9 | Программирование | hard | Программирование: продвинутые темы |

Каждый вопрос содержит 4 варианта ответа, индекс правильного ответа и пояснение — ровно в формате, который ожидает [`models.create_quiz()`](backend/models.py:225).

## Артефакты

- [`backend/quiz.db`](backend/quiz.db) — база данных SQLite (создана автоматически через [`models.init_db()`](backend/models.py:53)); записано 9 викторин / 45 вопросов, уровень пользователя `user_id=1` = 3.
- [`backend/seed_data.json`](backend/seed_data.json:1) — отдельный JSON-файл с теми же данными, сгруппированными по темам.
- [`backend/seed_data.py`](backend/seed_data.py:1) — сам скрипт-сидер.

## Повторный запуск

```
cd backend
python seed_data.py            # добавит только отсутствующие викторины
python seed_data.py --reset    # очистит викторины и зальёт заново
```

Скрипт идемпотентен: повторный запуск без `--reset` пропускает уже существующие по названию викторины. Совместим с эндпоинтом [`GET /api/quizzes`](backend/main.py:94) — при уровне 3 викторины `medium` будут помечены `recommended: true` и подняты вверх списка.

