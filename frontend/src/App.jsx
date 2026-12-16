
function App() {
  return (
    <div className="min-h-screen bg-zinc-950 text-zinc-100">
      <header className="border-b border-zinc-800 px-8 py-5">
        <h1 className="text-2xl font-bold tracking-tight">
          Note<span className="text-blue-500">Safe</span>
        </h1>
        <p className="mt-1 text-sm text-zinc-500">
          Your private AI knowledge assistant
        </p>
      </header>

      <main className="mx-auto max-w-5xl px-8 py-16">
        <div className="mb-10">
          <h2 className="text-3xl font-semibold">
            Welcome to NoteSafe.
          </h2>
          <p className="mt-3 text-zinc-400">
            Your documents. Your AI. Your privacy.
          </p>
        </div>

        <section className="rounded-xl border border-zinc-800 bg-zinc-900 p-8">
          <div className="mb-5 text-3xl">📁</div>
          <h3 className="text-xl font-semibold">Your knowledge base</h3>
          <p className="mt-2 text-sm text-zinc-400">
            Your uploaded documents will appear here.
          </p>

          <button
            disabled
            className="mt-6 cursor-not-allowed rounded-lg bg-blue-600 px-5 py-2.5 text-sm font-medium text-white opacity-60"
          >
            Upload documents — coming soon
          </button>
        </section>

        <p className="mt-8 text-center text-xs text-zinc-600">
          NoteSafe · Local-first AI · Currently in development
        </p>
      </main>
    </div>
  )
}

export default App
