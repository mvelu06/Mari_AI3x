export default function AnswerSection({ summary }) {

    if (!summary) return null;

    return (

        <div className="bg-slate-900 rounded-2xl p-6 mt-8">

            <h2 className="text-2xl font-bold mb-4">
                🤖 AI Summary
            </h2>

            <p className="text-slate-300 whitespace-pre-wrap">
                {summary}
            </p>

        </div>

    );

}