export default function ChunkCard({ chunk }) {

    return (

        <div className="bg-slate-900 rounded-xl p-5 border border-slate-800">

            <div className="flex justify-between">

                <h3 className="font-semibold">

                    {chunk.id}

                </h3>

                <span className="text-green-400">

                    {chunk.similarity}%

                </span>

            </div>

            <p className="text-slate-300 mt-4 whitespace-pre-wrap">

                {chunk.text}

            </p>

        </div>

    );

}