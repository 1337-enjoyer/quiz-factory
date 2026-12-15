import { useEffect, useRef, useState } from 'react'
import { difficultyMeta, formatDate } from '../utils'

/**
 * Панель уровня пользователя: текущий уровень, журнал адаптации и сброс.
 * @param {{ levelInfo: object|null, onReset: () => void, resetting: boolean }} props
 */
export default function LevelPanel({ levelInfo, onReset, resetting }) {
  const [open, setOpen] = useState(false)
  const wrapperRef = useRef(null)

  // Закрываем выпадающий журнал по клику вне панели.
  useEffect(() => {
    if (!open) return undefined
    const handleClick = (event) => {
      if (wrapperRef.current && !wrapperRef.current.contains(event.target)) {
        setOpen(false)
      }
    }
    document.addEventListener('mousedown', handleClick)
    return () => document.removeEventListener('mousedown', handleClick)
  }, [open])

  const level = levelInfo?.level ?? 3
  const meta = difficultyMeta(levelInfo?.difficulty)
  const log = levelInfo?.log ?? []

  return (
    <div ref={wrapperRef} className="relative flex items-center gap-2">
      <div className="flex items-center gap-2 rounded-xl bg-slate-800/60 px-3 py-2 ring-1 ring-white/10">
        <span className="text-xs uppercase tracking-wide text-slate-400">
          Уровень
        </span>
        <span className="text-lg font-bold text-white">{level}</span>
        <span className={`rounded-full px-2 py-0.5 text-xs ring-1 ${meta.badge}`}>
          {meta.label}
        </span>
      </div>

      <button
        type="button"
        onClick={() => setOpen((value) => !value)}
        className="rounded-xl bg-slate-800/60 px-3 py-2 text-sm font-medium text-slate-200 ring-1 ring-white/10 transition hover:bg-slate-700/60"
      >
        Журнал
      </button>

      <button
        type="button"
        onClick={onReset}
        disabled={resetting}
        className="rounded-xl bg-slate-800/60 px-3 py-2 text-sm font-medium text-slate-200 ring-1 ring-white/10 transition hover:bg-slate-700/60 disabled:cursor-not-allowed disabled:opacity-50"
      >
        {resetting ? 'Сброс…' : 'Сброс'}
      </button>

      {open && (
        <div className="absolute right-0 top-full z-40 mt-2 w-80 rounded-xl bg-slate-800 p-4 text-sm shadow-2xl ring-1 ring-white/10">
          <p className="mb-2 font-semibold text-white">Журнал адаптации</p>
          {log.length === 0 ? (
            <p className="text-slate-400">
              Пока пусто — пройдите викторину, и уровень изменится.
            </p>
          ) : (
            <ul className="space-y-2">
              {log.map((entry) => (
                <li key={entry.id} className="rounded-lg bg-slate-900/60 p-2">
                  <div className="flex items-center justify-between text-slate-200">
                    <span>
                      Уровень {entry.old_level} → {entry.new_level}
                    </span>
                    <span className="text-xs text-slate-500">
                      {formatDate(entry.created_at)}
                    </span>
                  </div>
                  <div className="text-xs text-slate-400">{entry.reason}</div>
                </li>
              ))}
            </ul>
          )}
        </div>
      )}
    </div>
  )
}
