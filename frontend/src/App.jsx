import { useState } from "react";

import api from "./services/api";

import Header from "./components/header";
import ProgressTracker from "./components/ProgressTracker";
import UploadCard from "./components/UploadCard";
import StatsCards from "./components/StatsCards";
import AskSection from "./components/AskSection";
import AnswerSection from "./components/AnswerSection";
import RetrievedChunks from "./components/RetrievedChunks";
import TestCases from "./components/TestCases";
import DownloadButton from "./components/DownloadButton";

function App() {
  const [question, setQuestion] = useState("");
  const [summary, setSummary] = useState("");
  const [chunks, setChunks] = useState([]);
  const [testCases, setTestCases] = useState([]);
  const [loading, setLoading] = useState(false);

  async function askQuestion() {
    if (!question.trim()) return;

    setLoading(true);

    try {
      const res = await api.post("/ask", {
        question,
      });

      console.log(res.data);

      if (res.data.success) {
        setSummary(res.data.summary || "");
        setChunks(res.data.retrieved_chunks || []);
        setTestCases(res.data.test_cases || []);
      } else {
        alert(res.data.error || "Failed to generate test cases.");
      }
    } catch (err) {
      console.error(err);
      alert("Backend error");
    }

    setLoading(false);
  }

  return (
    <div className="min-h-screen bg-slate-950 text-white">
      <div className="max-w-7xl mx-auto px-8 py-6">

        <Header />

        <ProgressTracker />

        <UploadCard />

        <StatsCards />

        <AskSection
          question={question}
          setQuestion={setQuestion}
          askQuestion={askQuestion}
          loading={loading}
        />

        <AnswerSection summary={summary} />

        <TestCases testCases={testCases} />

        {/* Show Download button only after test cases are generated */}
        {testCases.length > 0 && (
          <DownloadButton />
        )}

        <RetrievedChunks chunks={chunks} />

      </div>
    </div>
  );
}

export default App;