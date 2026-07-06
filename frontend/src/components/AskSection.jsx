import { Send } from "lucide-react";

export default function AskSection({
  question,
  setQuestion,
  askQuestion,
  loading,
}) {
  return (
    <div className="bg-slate-900 rounded-2xl p-8 my-8">
      <h2 className="text-xl font-semibold mb-6">
        Ask anything about your documents
      </h2>

      <div className="flex gap-4">
        <input
          type="text"
          value={question}
          onChange={(e) => setQuestion(e.target.value)}
          placeholder="What are the login acceptance criteria?"
          className="flex-1 bg-slate-800 border border-slate-700 rounded-xl p-4 text-white outline-none"
        />

        <button
          type="button"
          onClick={askQuestion}
          disabled={loading}
          className="bg-emerald-500 hover:bg-emerald-600 px-6 rounded-xl"
        >
          {loading ? "Thinking..." : <Send size={20} />}
        </button>
      </div>
    </div>
  );
}