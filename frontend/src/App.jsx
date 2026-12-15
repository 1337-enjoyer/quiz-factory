import { useCallback, useEffect, useRef, useState } from 'react'
import { fetchLevel, fetchQuizzes, resetProgress } from './api'
import LevelPanel from './components/LevelPanel'
import QuizCard from './components/QuizCard'
import QuizPlayer from './components/QuizPlayer'
import QuizSortFilter from './components/QuizSortFilter'

// Сколько викторин грузим за раз. Первая страница (самые популярные) — 20.
const PAGE_SIZE = 20

export default function App() {
  const [quizzes, setQuizzes] = useState([])
  const [offset, setOffset] = useState(0)
  const [hasMore, setHasMore] = useState(true)
  const [loading, setLoading] = useState(false)
  const [error, setError] = useState(null)

  const [levelInfo, setLevelInfo] = useState(null)
  const [resetting, setResetting] = useState(false)

  const [activeQuizId, setActiveQuizId] = useState(null)
  const [sort, setSort] = useState('easy_to_hard')

  const loadingRef = useRef(false)
  const sentinelRef = useRef(null)

  const loadLevel = useCallback(async () => {
    try {
      setLevelInfo(await fetchLevel())
    } catch {
      // Уровень не критичен для показа каталога — тихо игнорируем.
    }
  }, [])

  const loadPage = useCallback(
    async (startOffset, { replace = false } = {}) => {
      if (loadingRef.current) return
      loadingRef.current = true
      setLoading(true)
      setError(null)
      try {
        const page = await fetchQuizzes({
          limit: PAGE_SIZE,
          offset: startOffset,
          sort,
        })
        setQuizzes((prev) => (replace ? page : [...prev, ...page]))
        setOffset(startOffset + page.length)
        setHasMore(page.length === PAGE_SIZE)
      } catch {
        setError(
          'Не удалось загрузить викторины. Проверьте, что backend запущен.',
        )
        setHasMore(false)
      } finally {
        loadingRef.current = false
        setLoading(false)
      }
    },
    [sort],
  )

  const refreshCatalog = useCallback(async () => {
    setQuizzes([])
    setOffset(0)
    setHasMore(true)
    await Promise.all([loadLevel(), loadPage(0, { replace: true })])
  }, [loadLevel, loadPage])

  // Первичная загрузка каталога и уровня.
  useEffect(() => {
    refreshCatalog()
  }, [refreshCatalog])

  // Бесконечная прокрутка: догрузка при появлении «маячка» в зоне видимости.
  useEffect(() => {
    const node = sentinelRef.current
    if (!node || !hasMore || activeQuizId !== null) return undefined

    const observer = new IntersectionObserver(
      (entries) => {
        if (entries[0].isIntersecting && !loadingRef.current) {
          loadPage(offset)
        }
      },
      { rootMargin: '400px' },
    )
    observer.observe(node)
    return () => observer.disconnect()
  }, [offset, hasMore, activeQuizId, loadPage])

  const handleReset = async () => {
    setResetting(true)
    try {
      await resetProgress()
      await refreshCatalog()
    } catch {
      setError('Не удалось сбросить уровень')
    } finally {
      setResetting(false)
    }
  }

  const handleExitQuiz = () => {
    setActiveQuizId(null)
    // Уровень мог измениться — пересобираем каталог с новой сортировкой.
    refreshCatalog()
  }

  return (
    <div className="min-h-screen bg-slate-900 text-slate-100">
      <header className="sticky top-0 z-30 border-b border-white/10 bg-slate-900/80 backdrop-blur">
        <div className="mx-auto flex max-w-6xl flex-wrap items-center justify-between gap-3 px-4 py-3">
          <div className="flex items-center gap-2">
            <span className="text-xl font-bold tracking-tight text-white">
              Quiz Factory
            </span>
            <span className="hidden rounded-full bg-indigo-500/15 px-2 py-0.5 text-xs font-medium text-indigo-300 ring-1 ring-indigo-500/30 sm:inline">
              адаптивный каталог
            </span>
          </div>
          <LevelPanel
            levelInfo={levelInfo}
            onReset={handleReset}
            resetting={resetting}
          />
        </div>
      </header>

      <main className="mx-auto max-w-6xl px-4 py-8">
        {activeQuizId !== null ? (
          <QuizPlayer
            quizId={activeQuizId}
            onExit={handleExitQuiz}
            onFinished={loadLevel}
          />
        ) : (
          <>
            <section className="mb-6 flex flex-wrap items-end justify-between gap-3">
              <div>
                <h1 className="text-2xl font-bold text-white">Викторины</h1>
                <p className="mt-1 text-sm text-slate-400">
                  Выберите порядок отображения. Прокрутите вниз, чтобы
                  загрузить ещё.
                </p>
              </div>
              <QuizSortFilter value={sort} onChange={setSort} />
            </section>

            {error && (
              <div className="mb-6 rounded-xl bg-rose-500/10 px-4 py-3 text-sm text-rose-300 ring-1 ring-rose-500/30">
                {error}
              </div>
            )}

            {quizzes.length === 0 && !loading ? (
              <div className="rounded-2xl bg-slate-800/60 p-8 text-center ring-1 ring-white/10">
                <p className="text-slate-300">Пока нет викторин.</p>
                <p className="mt-1 text-sm text-slate-500">
                  Залейте тестовые данные:{' '}
                  <code className="rounded bg-slate-900 px-1.5 py-0.5">
                    python seed_data.py
                  </code>
                </p>
              </div>
            ) : (
              <div className="grid grid-cols-1 gap-4 sm:grid-cols-2 lg:grid-cols-3">
                {quizzes.map((quiz) => (
                  <QuizCard
                    key={quiz.id}
                    quiz={quiz}
                    onStart={setActiveQuizId}
                  />
                ))}
              </div>
            )}

            {hasMore && (
              <div
                ref={sentinelRef}
                className="flex justify-center py-8 text-sm text-slate-500"
              >
                {loading ? 'Загрузка…' : 'Прокрутите вниз…'}
              </div>
            )}
            {!hasMore && quizzes.length > 0 && (
              <p className="py-8 text-center text-sm text-slate-600">
                Это все викторины.
              </p>
            )}
          </>
        )}
      </main>
    </div>
  )
}
