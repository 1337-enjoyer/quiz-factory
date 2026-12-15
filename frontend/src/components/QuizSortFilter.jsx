// Переключатель порядка отображения викторин в каталоге.
const OPTIONS = [
  { value: 'easy_to_hard', label: 'Вес ↑ (лёгкие → сложные)' },
  { value: 'hard_to_easy', label: 'Вес ↓ (сложные → лёгкие)' },
  { value: 'level_first', label: 'Под мой уровень' },
]

/**
 * Фильтр сортировки каталога.
 * @param {{ value: string, onChange: (value: string) => void }} props
 */
export default function QuizSortFilter({ value, onChange }) {
  return (
    <div
      role="group"
      aria-label="Сортировка викторин"
      className="inline-flex flex-wrap gap-1 rounded-lg bg-slate-800/60 p-1 ring-1 ring-white/10"
    >
      {OPTIONS.map((option) => {
        const active = value === option.value
        return (
          <button
            key={option.value}
            type="button"
            onClick={() => onChange(option.value)}
            aria-pressed={active}
            className={`rounded-md px-3 py-1.5 text-sm font-medium transition ${
              active
                ? 'bg-indigo-600 text-white'
                : 'text-slate-300 hover:bg-slate-700/60 hover:text-white'
            }`}
          >
            {option.label}
          </button>
        )
      })}
    </div>
  )
}
