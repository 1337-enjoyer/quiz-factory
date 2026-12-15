import { difficultyMeta, formatWeight, pluralRu } from '../utils'

/**
 * Карточка викторины в каталоге.
 * @param {{ quiz: object, onStart: (id: number) => void }} props
 */
export default function QuizCard({ quiz, onStart }) {
  const meta = difficultyMeta(quiz.difficulty)

  return (
    <article className="group flex flex-col rounded-2xl bg-slate-800/60 p-5 ring-1 ring-white/10 transition hover:bg-slate-800 hover:ring-indigo-500/50">
      <div className="flex flex-wrap items-center gap-2">
        <span
          className={`inline-flex items-center rounded-full px-2.5 py-0.5 text-xs font-medium ring-1 ${meta.badge}`}
        >
          {meta.label}
        </span>
        <span className="inline-flex items-center rounded-full bg-slate-500/15 px-2.5 py-0.5 text-xs font-medium text-slate-300 ring-1 ring-slate-500/30">
          Вес {formatWeight(quiz.weight)}
        </span>
        {quiz.recommended && (
          <span className="inline-flex items-center rounded-full bg-indigo-500/15 px-2.5 py-0.5 text-xs font-medium text-indigo-300 ring-1 ring-indigo-500/30">
            Рекомендуем
          </span>
        )}
      </div>

      <h3 className="mt-3 text-lg font-semibold leading-snug text-white">
        {quiz.title}
      </h3>
      <p className="mt-1 text-sm text-slate-400">{quiz.topic}</p>

      <div className="mt-4 flex items-center gap-2 text-xs text-slate-500">
        <span>
          {quiz.question_count}{' '}
          {pluralRu(quiz.question_count, ['вопрос', 'вопроса', 'вопросов'])}
        </span>
        <span aria-hidden="true">•</span>
        <span>
          {quiz.plays}{' '}
          {pluralRu(quiz.plays, [
            'прохождение',
            'прохождения',
            'прохождений',
          ])}
        </span>
      </div>

      <button
        type="button"
        onClick={() => onStart(quiz.id)}
        className="mt-5 w-full rounded-lg bg-indigo-600 py-2.5 font-semibold text-white transition hover:bg-indigo-500 focus:outline-none focus-visible:ring-2 focus-visible:ring-indigo-400"
      >
        Пройти
      </button>
    </article>
  )
}
