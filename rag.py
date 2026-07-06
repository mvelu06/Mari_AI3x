import os
import json
import chromadb
from dotenv import load_dotenv
from groq import Groq
from openpyxl import Workbook

# -----------------------------
# Trigger the load BEFORE initializing the Groq client
# -----------------------------
load_dotenv()

# -----------------------------
# Initialize Groq
# -----------------------------
client = Groq(
    api_key=os.getenv("GROQ_API_KEY")  # Set this in your environment
)

# -----------------------------
# Quick sanity check
# -----------------------------
if os.getenv("GROQ_API_KEY"):
    print("API Key loaded successfully!")
else:
    print("Failed to load API Key. Check your .env file location.")


# -----------------------------
# Connect to ChromaDB
# -----------------------------
chroma_client = chromadb.PersistentClient(path="./chroma_db")
collection = chroma_client.get_collection("Docs")


def generate_test_cases(question):
    """
    Generate test cases using RAG + Groq
    Returns everything required for the React dashboard.
    """

    # -----------------------------
    # Retrieve relevant chunks
    # -----------------------------
    results = collection.query(
        query_texts=[question],
        n_results=3
    )

    documents = results["documents"][0]

    if not documents:
         return {
        "success": False,
        "error": "No relevant documents found in ChromaDB."
    }

    ids = results.get("ids", [[]])[0]
    distances = results.get("distances", [[]])[0]

    context = "\n\n".join(documents)
    

    # -----------------------------
    # LLM Prompt
    # -----------------------------
    prompt = f"""
You are an Expert QA Automation Engineer.

Use ONLY the retrieved context below.

Context:
{context}

User Question:
{question}

Instructions:

- Generate test cases ONLY for the application or module explicitly mentioned in the user's question.
- Ignore any information related to other applications or modules, even if it appears in the retrieved context.
- Do NOT invent requirements.
- If the requested application is not found in the retrieved context, return:
  {{
    "summary": "No relevant information found.",
    "test_cases": []
  }}

Generate at least 15 comprehensive functional test cases covering:
- Positive scenarios
- Negative scenarios
- Boundary conditions
- Validation checks
- Error handling

Return ONLY raw JSON.
Do NOT wrap the JSON inside markdown fences.
Do NOT include ```json or ``` in the response.

JSON Format:

{{
  "summary": "Short summary",

  "test_cases": [
    {{
      "Test Case ID": "TC001",
      "Module": "",
      "Title": "",
      "Precondition": "",
      "Test Data": "",
      "Steps": "Step1\\nStep2",
      "Expected Result": "",
      "Priority": "High",
      "Type": "Positive"
    }}
  ]
}}
"""

    response = client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=[
            {
                "role": "user",
                "content": prompt
            }
        ],
        temperature=0.2
    )

    content = response.choices[0].message.content.strip()

    # Remove markdown if Groq returns it
    if content.startswith("```json"):
        content = content.replace("```json", "", 1)

    if content.startswith("```"):
        content = content.replace("```", "", 1)

    if content.endswith("```"):
        content = content[:-3]

    content = content.strip()

    # -----------------------------
    # Parse JSON
    # -----------------------------
    try:
        result = json.loads(content)

        summary = result.get("summary", "")
        test_cases = result.get("test_cases", [])

    except Exception:

        return {
            "success": False,
            "error": content
        }

    # -----------------------------
    # Generate Excel
    # -----------------------------
    wb = Workbook()
    ws = wb.active
    ws.title = "Test Cases"

    headers = [
        "Test Case ID",
        "Module",
        "Title",
        "Precondition",
        "Test Data",
        "Steps",
        "Expected Result",
        "Priority",
        "Type"
    ]

    for col, header in enumerate(headers, start=1):
        ws.cell(row=1, column=col).value = header

    row = 2

    for tc in test_cases:

        ws.cell(row=row, column=1).value = tc.get("Test Case ID", "")
        ws.cell(row=row, column=2).value = tc.get("Module", "")
        ws.cell(row=row, column=3).value = tc.get("Title", "")
        ws.cell(row=row, column=4).value = tc.get("Precondition", "")
        ws.cell(row=row, column=5).value = tc.get("Test Data", "")
        ws.cell(row=row, column=6).value = tc.get("Steps", "")
        ws.cell(row=row, column=7).value = tc.get("Expected Result", "")
        ws.cell(row=row, column=8).value = tc.get("Priority", "")
        ws.cell(row=row, column=9).value = tc.get("Type", "")

        row += 1

    output_file = "Generated_Test_Cases.xlsx"

    wb.save(output_file)

    # -----------------------------
    # Build Retrieved Chunks
    # -----------------------------
    retrieved_chunks = []

    for i, doc in enumerate(documents):

        similarity = None

        if distances:
            similarity = round(1 - distances[i], 4)

        retrieved_chunks.append({
            "id": ids[i],
            "text": doc,
            "similarity": similarity
        })

    # -----------------------------
    # Dashboard Statistics
    # -----------------------------
    stats = {
        "status": "Ready",
        "documents": collection.count(),
        "chunks": len(documents)
    }

    # -----------------------------
    # Return to React
    # -----------------------------
    return {

        "success": True,

        "summary": summary,

        "test_cases": test_cases,

        "retrieved_chunks": retrieved_chunks,

        "stats": stats,

        "excel_file": output_file
    }