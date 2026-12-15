// Небольшие презентационные утилиты (чистый JS, без зависимостей).

// Метки и стили Tailwind для уровней сложности викторин.
const DIFFICULTY_META = {
  easy: {
    label: 'Лёгкий',
    badge: 'bg-emerald-500/15 text-emerald-300 ring-emerald-500/30',
  },
  medium: {
    label: 'Средний',
    badge: 'bg-amber-500/15 text-amber-300 ring-amber-500/30',
  },
  hard: {
    label: 'Сложный',
    badge: 'bg-rose-500/15 text-rose-300 ring-rose-500/30',
  },
}

/**
 * Метаданные сложности (метка + классы бейджа) с безопасным фолбэком.
 * @param {string} [difficulty]
 */
export function difficultyMeta(difficulty) {
  return (
    DIFFICULTY_META[difficulty] ?? {
      label: difficulty || '—',
      badge: 'bg-slate-500/15 text-slate-300 ring-slate-500/30',
    }
  )
}

/**
 * Вес сложности в виде строки с одним знаком после запятой.
 * @param {number} weight
 */
export function formatWeight(weight) {
  const value = Number(weight)
  if (!Number.isFinite(value)) return '—'
  return value.toFixed(1)
}

/**
 * Русское склонение по числу.
 * @param {number} n
 * @param {[string, string, string]} forms — [1, 2-4, 5+]
 */
export function pluralRu(n, [one, few, many]) {
  const abs = Math.abs(n) % 100
  const last = abs % 10
  if (abs > 10 && abs < 20) return many
  if (last > 1 && last < 5) return few
  if (last === 1) return one
  return many
}

/** Человекочитаемая дата из ISO-строки (UTC → локаль). */
export function formatDate(iso) {
  if (!iso) return ''
  const date = new Date(iso)
  if (Number.isNaN(date.getTime())) return ''
  return date.toLocaleString('ru-RU', {
    day: '2-digit',
    month: '2-digit',
    hour: '2-digit',
    minute: '2-digit',
  })
}
