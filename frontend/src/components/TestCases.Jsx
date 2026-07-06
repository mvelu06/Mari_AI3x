export default function TestCases({ testCases = [] }) {

  if (testCases.length === 0) return null;

  return (
    <div className="bg-slate-900 rounded-2xl p-8 my-8">

      <h2 className="text-3xl font-bold mb-6">
        🧪 Generated Test Cases
      </h2>

      <div className="overflow-x-auto">

        <table className="w-full text-left border-collapse">

          <thead>

            <tr className="bg-slate-800">

              <th className="p-4">ID</th>
              <th className="p-4">Module</th>
              <th className="p-4">Title</th>
              <th className="p-4">Priority</th>
              <th className="p-4">Type</th>

            </tr>

          </thead>

          <tbody>

            {testCases.map((tc) => (

              <tr
                key={tc["Test Case ID"]}
                className="border-b border-slate-700 hover:bg-slate-800 transition"
              >

                <td className="p-4 font-semibold">
                  {tc["Test Case ID"]}
                </td>

                <td className="p-4">
                  {tc.Module}
                </td>

                <td className="p-4">
                  <div className="font-medium">
                    {tc.Title}
                  </div>

                  <div className="text-sm text-slate-400 mt-2">
                    <strong>Expected:</strong> {tc["Expected Result"]}
                  </div>

                  <div className="text-sm text-slate-500 whitespace-pre-wrap mt-2">
                    {tc.Steps}
                  </div>

                </td>

                <td className="p-4">

                  <span
                    className={`px-3 py-1 rounded-full text-sm ${
                      tc.Priority === "High"
                        ? "bg-red-500/20 text-red-400"
                        : tc.Priority === "Medium"
                        ? "bg-yellow-500/20 text-yellow-400"
                        : "bg-green-500/20 text-green-400"
                    }`}
                  >
                    {tc.Priority}
                  </span>

                </td>

                <td className="p-4">

                  <span
                    className={`px-3 py-1 rounded-full text-sm ${
                      tc.Type === "Positive"
                        ? "bg-emerald-500/20 text-emerald-400"
                        : "bg-pink-500/20 text-pink-400"
                    }`}
                  >
                    {tc.Type}
                  </span>

                </td>

              </tr>

            ))}

          </tbody>

        </table>

      </div>

    </div>
  );
}