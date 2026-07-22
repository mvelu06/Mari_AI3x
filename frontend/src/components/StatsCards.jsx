import { CheckCircle, Database, FileText } from "lucide-react";

export default function StatsCards() {
  const cards = [
    {
      title: "Ready",
      value: "System Status",
      icon: <CheckCircle size={28} />,
      color: "text-green-400",
    },
    {
      title: "15",
      value: "Chunks Indexed",
      icon: <Database size={28} />,
      color: "text-violet-400",
    },
    {
      title: "1",
      value: "Txt Loaded",
      icon: <FileText size={28} />,
      color: "text-orange-400",
    },
  ];

  return (
    <div className="grid md:grid-cols-3 gap-6 my-8">
      {cards.map((card) => (
        <div
          key={card.title}
          className="bg-slate-900 rounded-2xl p-6 border border-slate-800"
        >
          <div className={card.color}>{card.icon}</div>

          <h2 className="text-3xl font-bold mt-4">{card.title}</h2>

          <p className="text-slate-400 mt-2 uppercase tracking-wide text-sm">
            {card.value}
          </p>
        </div>
      ))}
    </div>
  );
}