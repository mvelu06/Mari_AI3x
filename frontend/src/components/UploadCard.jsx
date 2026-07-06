import { UploadCloud } from "lucide-react";

export default function UploadCard() {
  return (
    <div className="bg-slate-900 rounded-2xl border-2 border-dashed border-slate-700 p-12 text-center my-8">

      <UploadCloud
        size={50}
        className="mx-auto text-emerald-400"
      />

      <h2 className="text-2xl font-semibold mt-6">
        Documents Loaded
      </h2>

      <p className="text-slate-400 mt-3">
        Click or drag files here
      </p>

    </div>
  );
}