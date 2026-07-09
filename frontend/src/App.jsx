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

  const [currentStep, setCurrentStep] = useState(-1);

  const delay = (ms) => new Promise(resolve => setTimeout(resolve, ms));

async function askQuestion() {
  if (!question.trim()) return;

  setLoading(true);

  // Reset previous results
  setSummary("");
  setChunks([]);
  setTestCases([]);

  // Start pipeline animation
  setCurrentStep(0); // PDF
  await delay(500);

  setCurrentStep(1); // Chunk
  await delay(500);

  setCurrentStep(2); // Embed
  await delay(500);

  setCurrentStep(3); // Store
  await delay(500);

  setCurrentStep(4); // Retrieve

  try {
    const res = await api.post("/ask", {
      question,
    });

    // Backend completed
    setCurrentStep(5); // Answer
    await delay(500);

    if (res.data.success) {
      setSummary(res.data.summary || "");
      setChunks(res.data.retrieved_chunks || []);
      setTestCases(res.data.test_cases || []);

      // Mark all steps completed
      setCurrentStep(6);
    } else {
      alert(res.data.error || "Failed.");
    }

  } catch (err) {
    console.error(err);
    alert("Backend error");
    setCurrentStep(-1);
  }

  setLoading(false);
}

  return (
    <div className="min-h-screen bg-slate-950 text-white">
      <div className="max-w-7xl mx-auto px-8 py-6">

        <Header />

        <ProgressTracker currentStep={currentStep} />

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