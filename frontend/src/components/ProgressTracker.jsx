import {
  FileText,
  Scissors,
  Brain,
  Database,
  Search,
  MessageSquare,
  CheckCircle,
} from "lucide-react";

const steps = [
  { name: "PDF", icon: FileText, completed: true },
  { name: "Chunk", icon: Scissors, completed: true },
  { name: "Embed", icon: Brain, completed: true },
  { name: "Store", icon: Database, completed: true },
  { name: "Retrieve", icon: Search, completed: true },
  { name: "Answer", icon: MessageSquare, completed: true },
];

export default function ProgressTracker() {
  return (
    <div className="bg-slate-900 rounded-2xl p-6 mb-8">
      <h2 className="font-semibold mb-6 text-center text-xl">
        RAG Pipeline
      </h2>

      <div className="flex justify-between items-center">
        {steps.map((step, index) => {
          const Icon = step.icon;

          return (
            <div key={step.name} className="flex items-center">
              <div className="flex flex-col items-center relative">
                {/* Tick Mark */}
                {step.completed && (
                  <CheckCircle
                    size={18}
                    className="absolute -top-2 -right-2 text-emerald-400 bg-slate-900 rounded-full"
                  />
                )}

                {/* Main Icon */}
                <div className="w-14 h-14 rounded-full bg-emerald-500 flex items-center justify-center">
                  <Icon size={24} className="text-white" />
                </div>

                <span className="mt-3 text-sm">
                  {step.name}
                </span>
              </div>

              {index < steps.length - 1 && (
                <div className="w-20 h-1 bg-emerald-500 mx-4 rounded-full" />
              )}
            </div>
          );
        })}
      </div>
    </div>
  );
}