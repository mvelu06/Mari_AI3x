import { Database } from "lucide-react";

export default function Header() {
  return (
    <div className="text-center py-10">

      <div className="inline-flex items-center justify-center w-16 h-16 rounded-full bg-emerald-500/20 mb-4">

        <Database className="text-emerald-400" size={32} />

      </div>

      <h1 className="text-5xl font-bold">
        RAG Explorer
      </h1>

      <p className="text-slate-400 mt-3 text-lg">
        AI Powered Document Intelligence
      </p>

    </div>
  );
}