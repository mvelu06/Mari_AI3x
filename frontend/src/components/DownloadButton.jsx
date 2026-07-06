import { Download } from "lucide-react";

export default function DownloadButton() {

  const downloadExcel = () => {
    window.open("http://127.0.0.1:8000/download", "_blank");
  };

  return (
    <div className="my-6">

      <button
        onClick={downloadExcel}
        className="bg-emerald-500 hover:bg-emerald-600 px-6 py-3 rounded-xl flex items-center gap-2"
      >
        <Download size={20} />
        Download Excel
      </button>

    </div>
  );
}