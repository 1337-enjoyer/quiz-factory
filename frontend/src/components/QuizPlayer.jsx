import { useEffect, useState } from 'react'
import { fetchQuiz, submitQuiz } from '../api'
import { formatWeight } from '../utils'

/** Экран результата после завершения викторины. */
function ResultView({ result, quiz, onRestart, onExit }) {
  const improved = result.new_level > result.old_level
  const dropped = result.new_level < result.old_level
  const levelColor = improved
    ? 'text-emerald-400'
    : dropped
      ? 'text-rose-400'
      : 'text-slate-200'

  // Рост веса = викторина стала сложнее, падение = проще.
  const weightUp = result.new_weight > result.old_weight
  const weightDown = result.new_weight < result.old_weight
  const weightColor = weightUp
    ? 'text-rose-400'
    : weightDown
      ? 'text-emerald-400'
      : 'text-slate-200'

  const review = result.review ?? []
  const incorrect = review.filter((item) => !item.is_correct)

  return (
    <div className="mx-auto max-w-xl text-center">
      <h2 className="text-xl font-semibold text-white">{quiz.title}</h2>
      <p className="mt-1 text-sm text-slate-400">Викторина пройдена</p>

      <div className="mt-6 rounded-2xl bg-slate-800/60 p-8 ring-1 ring-white/10">
        <div className="text-5xl font-bold text-white">{result.percent}%</div>
        <p className="mt-2 text-slate-300">
          Правильно {result.correct} из {result.total}
        </p>

        <div className="mt-6 flex items-center justify-center gap-3 text-lg">
          <span className="text-slate-400">{result.old_level}</span>
          <span className="text-slate-500" aria-hidden="true">
            →
          </span>
          <span className={`font-bold ${levelColor}`}>{result.new_level}</span>
        </div>
        <p className={`mt-1 text-sm ${levelColor}`}>{result.changes}</p>
        <p className="mt-1 text-xs text-slate-500">
          correct_rate = {Math.round(result.correct_rate * 100)}%
        </p>

        <div className="mt-5 border-t border-white/10 pt-4">
          <p className="text-xs uppercase tracking-wide text-slate-500">
            Вес сложности викторины
          </p>
          <div className="mt-1 flex items-center justify-center gap-3 text-lg">
            <span className="text-slate-400">
              {formatWeight(result.old_weight)}
            </span>
            <span className="text-slate-500" aria-hidden="true">
              →
            </span>
            <span className={`font-bold ${weightColor}`}>
              {formatWeight(result.new_weight)}
            </span>
          </div>
          <p className={`mt-1 text-sm ${weightColor}`}>
            {result.weight_changes}
          </p>
        </div>
      </div>

      {incorrect.length > 0 && (
        <div className="mt-6 text-left">
          <h3 className="mb-3 text-sm font-semibold uppercase tracking-wide text-slate-400">
            Разбор ошибок ({incorrect.length})
          </h3>
          <div className="space-y-3">
            {incorrect.map((item, itemIndex) => (
              <div
                key={item.question_id}
                className="rounded-2xl bg-slate-800/60 p-5 ring-1 ring-white/10"
              >
                <p className="font-medium text-white">
                  {itemIndex + 1}. {item.question}
                </p>

                <div className="mt-3 space-y-2 text-sm">
                  {item.options.map((option, optionIndex) => {
                    const isCorrectOption = optionIndex === item.correct
                    const isSelectedOption = optionIndex === item.selected
                    const optionClass = isCorrectOption
                      ? 'bg-emerald-600/20 text-emerald-200 ring-emerald-500/60'
                      : isSelectedOption
                        ? 'bg-rose-600/20 text-rose-200 ring-rose-500/60'
                        : 'bg-slate-900/40 text-slate-300 ring-white/10'
                    return (
                      <div
                        key={optionIndex}
                        className={`flex items-center gap-2 rounded-lg px-3 py-2 ring-1 ${optionClass}`}
                      >
                        <span className="font-semibold">
                          {String.fromCharCode(65 + optionIndex)}.
                        </span>
                        <span>{option}</span>
                        {isSelectedOption && (
                          <span className="ml-auto shrink-0 text-xs">
                            ваш ответ
                          </span>
                        )}
                        {isCorrectOption && (
                          <span className="ml-auto shrink-0 text-xs">
                            верный ответ
                          </span>
                        )}
                      </div>
                    )
                  })}
                </div>

                {item.selected < 0 && (
                  <p className="mt-2 text-xs text-slate-500">
                    Ответ не был дан
                  </p>
                )}

                {item.explanation && (
                  <p className="mt-3 text-sm text-slate-300">
                    <span className="font-semibold text-indigo-300">
                      Пояснение:{' '}
                    </span>
                    {item.explanation}
                  </p>
                )}
              </div>
            ))}
          </div>
        </div>
      )}

      <div className="mt-6 flex items-center justify-center gap-3">
        <button
          type="button"
          onClick={onRestart}
          className="rounded-lg bg-slate-800/60 px-4 py-2 font-medium text-slate-200 ring-1 ring-white/10 transition hover:bg-slate-700/60"
        >
          Пройти заново
        </button>
        <button
          type="button"
          onClick={onExit}
          className="rounded-lg bg-indigo-600 px-5 py-2 font-semibold text-white transition hover:bg-indigo-500"
        >
          К списку
        </button>
      </div>
    </div>
  )
}

/**
 * Прохождение викторины: загрузка вопросов, ответы, отправка, результат.
 * @param {{ quizId: number, onExit: () => void, onFinished?: () => void }} props
 */
export default function QuizPlayer({ quizId, onExit, onFinished }) {
  const [quiz, setQuiz] = useState(null)
  const [loading, setLoading] = useState(true)
  const [error, setError] = useState(null)
  const [index, setIndex] = useState(0)
  const [answers, setAnswers] = useState({})
  const [submitting, setSubmitting] = useState(false)
  const [result, setResult] = useState(null)

  // Загрузка викторины при смене id.
  useEffect(() => {
    let alive = true
    setLoading(true)
    setError(null)
    setQuiz(null)
    setResult(null)
    setIndex(0)
    setAnswers({})

    fetchQuiz(quizId)
      .then((data) => {
        if (alive) setQuiz(data)
      })
      .catch(() => {
        if (alive) setError('Не удалось загрузить викторину')
      })
      .finally(() => {
        if (alive) setLoading(false)
      })

    return () => {
      alive = false
    }
  }, [quizId])

  const questions = quiz?.questions ?? []
  const total = questions.length
  const current = questions[index]
  const answeredCount = Object.keys(answers).length

  const restart = () => {
    setIndex(0)
    setAnswers({})
    setResult(null)
    setError(null)
  }

  const choose = (questionId, optionIndex) => {
    setAnswers((prev) => ({ ...prev, [questionId]: optionIndex }))
  }

  const handleSubmit = async () => {
    setSubmitting(true)
    setError(null)
    try {
      const payload = questions.map((question) => ({
        question_id: question.id,
        selected: answers[question.id] ?? -1,
      }))
      const data = await submitQuiz(quizId, payload)
      setResult(data)
      if (onFinished) onFinished()
    } catch {
      setError('Не удалось отправить ответы. Попробуйте ещё раз.')
    } finally {
      setSubmitting(false)
    }
  }

  if (loading) {
    return (
      <div className="flex min-h-[40vh] items-center justify-center text-slate-400">
        Загрузка викторины…
      </div>
    )
  }

  if (error && !quiz) {
    return (
      <div className="mx-auto max-w-md rounded-2xl bg-slate-800/60 p-6 text-center ring-1 ring-white/10">
        <p className="text-rose-300">{error}</p>
        <button
          type="button"
          onClick={onExit}
          className="mt-4 rounded-lg bg-indigo-600 px-4 py-2 font-semibold text-white transition hover:bg-indigo-500"
        >
          К списку
        </button>
      </div>
    )
  }

  if (result) {
    return (
      <ResultView
        result={result}
        quiz={quiz}
        onRestart={restart}
        onExit={onExit}
      />
    )
  }

  if (!current) {
    return (
      <div className="mx-auto max-w-md rounded-2xl bg-slate-800/60 p-6 text-center text-slate-300 ring-1 ring-white/10">
        <p>В этой викторине нет вопросов.</p>
        <button
          type="button"
          onClick={onExit}
          className="mt-4 rounded-lg bg-indigo-600 px-4 py-2 font-semibold text-white transition hover:bg-indigo-500"
        >
          К списку
        </button>
      </div>
    )
  }

  const selected = answers[current.id]
  const isLast = index === total - 1
  const progress = Math.round(((index + 1) / total) * 100)

  return (
    <div className="mx-auto max-w-2xl">
      <div className="mb-4 flex items-center justify-between gap-4">
        <button
          type="button"
          onClick={onExit}
          className="text-sm text-slate-400 transition hover:text-slate-200"
        >
          ← К списку
        </button>
        <span className="text-sm text-slate-400">
          Вопрос {index + 1} из {total}
        </span>
      </div>

      <h2 className="text-xl font-semibold text-white">{quiz.title}</h2>
      <p className="mb-4 text-sm text-slate-400">
        {quiz.topic} · вес сложности {formatWeight(quiz.weight)}
      </p>

      <div className="mb-6 h-2 w-full overflow-hidden rounded-full bg-slate-700/60">
        <div
          className="h-full rounded-full bg-indigo-500 transition-all"
          style={{ width: `${progress}%` }}
        />
      </div>

      <div className="rounded-2xl bg-slate-800/60 p-6 ring-1 ring-white/10">
        <p className="text-lg font-medium text-white">{current.question}</p>
        <div className="mt-5 space-y-2">
          {current.options.map((option, optionIndex) => {
            const active = selected === optionIndex
            return (
              <button
                key={optionIndex}
                type="button"
                onClick={() => choose(current.id, optionIndex)}
                className={`flex w-full items-center gap-3 rounded-xl px-4 py-3 text-left ring-1 transition ${
                  active
                    ? 'bg-indigo-600/20 text-white ring-indigo-500'
                    : 'bg-slate-900/40 text-slate-200 ring-white/10 hover:bg-slate-900/70'
                }`}
              >
                <span
                  className={`flex h-6 w-6 shrink-0 items-center justify-center rounded-full text-xs font-semibold ${
                    active
                      ? 'bg-indigo-500 text-white'
                      : 'bg-slate-700 text-slate-300'
                  }`}
                >
                  {String.fromCharCode(65 + optionIndex)}
                </span>
                <span>{option}</span>
              </button>
            )
          })}
        </div>
      </div>

      {error && <p className="mt-4 text-sm text-rose-300">{error}</p>}

      <div className="mt-6 flex items-center justify-between gap-3">
        <button
          type="button"
          onClick={() => setIndex((value) => Math.max(0, value - 1))}
          disabled={index === 0}
          className="rounded-lg bg-slate-800/60 px-4 py-2 font-medium text-slate-200 ring-1 ring-white/10 transition hover:bg-slate-700/60 disabled:opacity-40"
        >
          Назад
        </button>

        {isLast ? (
          <button
            type="button"
            onClick={handleSubmit}
            disabled={submitting}
            className="rounded-lg bg-emerald-600 px-5 py-2 font-semibold text-white transition hover:bg-emerald-500 disabled:opacity-60"
          >
            {submitting ? 'Проверяем…' : `Завершить (${answeredCount}/${total})`}
          </button>
        ) : (
          <button
            type="button"
            onClick={() => setIndex((value) => Math.min(total - 1, value + 1))}
            className="rounded-lg bg-indigo-600 px-5 py-2 font-semibold text-white transition hover:bg-indigo-500"
          >
            Далее
          </button>
        )}
      </div>
    </div>
  )
}
