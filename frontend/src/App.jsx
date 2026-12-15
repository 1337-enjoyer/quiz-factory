function App() {
  return (
    <div className="min-h-screen bg-slate-900 flex items-center justify-center p-8">
      <div className="bg-white rounded-2xl shadow-xl p-8 max-w-md w-full">
        <h1 className="text-3xl font-bold text-slate-800 mb-4">
          Tailwind работает ✅
        </h1>
        <p className="text-slate-600 mb-6">
          Сейчас всё будет =)
        </p>
        <button className="w-full bg-indigo-600 hover:bg-indigo-700 text-white font-semibold py-3 rounded-lg transition">
          Кнопка
        </button>
      </div>
    </div>
  )
}

export default App