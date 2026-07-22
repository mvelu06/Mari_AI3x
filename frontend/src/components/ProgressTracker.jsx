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
  { name: "Txt", icon: FileText },
  { name: "Chunk", icon: Scissors },
  { name: "Embed", icon: Brain },
  { name: "Store", icon: Database },
  { name: "Retrieve", icon: Search },
  { name: "Answer", icon: MessageSquare },
];

export default function ProgressTracker({ currentStep }) {
  return (
    <div className="bg-slate-900 rounded-2xl p-6 mb-8">
      <h2 className="font-semibold mb-6 text-center text-xl">
        RAG Pipeline
      </h2>

      <div className="flex justify-between items-center">
        {steps.map((step, index) => {
          const Icon = step.icon;

          const completed = index < currentStep;
          const active = index === currentStep;

          return (
            <div key={step.name} className="flex items-center flex-1">
              <div className="flex flex-col items-center relative">

                {/* Tick */}
                {completed && (
                  <CheckCircle
                    size={20}
                    className="absolute -top-2 -right-2 text-emerald-400 bg-slate-900 rounded-full"
                  />
                )}

                {/* Circle */}
                <div
                  className={`
                    w-14 h-14 rounded-full flex items-center justify-center transition-all duration-500
                    ${
                      completed
                        ? "bg-emerald-500"
                        : active
                        ? "bg-blue-500 animate-pulse"
                        : "bg-slate-700"
                    }
                  `}
                >
                  <Icon size={24} className="text-white" />
                </div>

                <span className="mt-3 text-sm text-white">
                  {step.name}
                </span>
              </div>

              {index < steps.length - 1 && (
                <div
                  className={`
                    flex-1 h-1 mx-4 rounded-full transition-all duration-500
                    ${
                      completed
                        ? "bg-emerald-500"
                        : "bg-slate-700"
                    }
                  `}
                />
              )}
            </div>
          );
        })}
      </div>
    </div>
  );
}