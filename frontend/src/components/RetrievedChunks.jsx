export default function RetrievedChunks({ chunks = [] }) {

  if (!chunks || chunks.length === 0) {
    return null;
  }

  return (
    <div className="bg-slate-900 rounded-2xl p-8 mt-8">
      <h2 className="text-xl font-semibold mb-6">
        Retrieved Chunks
      </h2>

      {chunks.map((chunk, index) => (
        <div
          key={index}
          className="bg-slate-800 rounded-xl p-4 mb-4"
        >
          <div className="text-emerald-400 mb-2">
            Similarity: {chunk.similarity}
          </div>

          <pre className="whitespace-pre-wrap text-sm text-slate-300">
            {chunk.text}
          </pre>
        </div>
      ))}
    </div>
  );
}