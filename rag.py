import os
import json
import chromadb
from dotenv import load_dotenv
from groq import Groq
from openpyxl import Workbook

# -----------------------------
# Trigger the load BEFORE initializing the Groq client
# -----------------------------
dotenv_path = r"C:\RAG\RAG_TC_Generator\.env"

load_dotenv(dotenv_path=dotenv_path, override=True)

print("Loaded .env from:", dotenv_path)
print("API Key:", os.getenv("GROQ_API_KEY")[:10] + "...")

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
    api_key = os.getenv("GROQ_API_KEY")

    print("API Key:", api_key[:10] + "..." if api_key else "Not Found")
    print("Length:", len(api_key) if api_key else 0)
else:
    print("Failed to load API Key. Check your .env file location.")


# -----------------------------
# Connect to ChromaDB
# -----------------------------


chroma_client = chromadb.PersistentClient(
    path=r"C:\RAG\RAG_TC_Generator\chroma_db"
)



collection = chroma_client.get_collection("Docs")
print("Document Count:", collection.count())

print("Current Directory:", os.getcwd())
print("Chroma Path:", os.path.abspath("./chroma_db"))
print("Collections:", [c.name for c in chroma_client.list_collections()])
print("Document Count:", collection.count())
print("IDs:", collection.get()["ids"])


def generate_test_cases(question):
    """
    Generate test cases using RAG + Groq
    Returns everything required for the React dashboard.
    """

        # -----------------------------
    # Detect application from metadata
    # -----------------------------
    question_lower = question.lower()

    # Read all applications stored in ChromaDB
    all_docs = collection.get(include=["metadatas"])

    applications = set()

    for metadata in all_docs["metadatas"]:
        if metadata and "application" in metadata:
            applications.add(metadata["application"])

    print("Available Applications:", applications)

    # Detect application mentioned in the question
    where_filter = None

    for app in applications:
        if app in question_lower:
            where_filter = {"application": app}
            break

    # -----------------------------
    # Retrieve relevant chunks
    # -----------------------------
    if where_filter:

        print("Searching only:", where_filter)

        print("Question:", question)
        print("Where Filter:", where_filter)

        results = collection.query(
        query_texts=[question],
        where=where_filter,
        n_results=1
        )
        
        

        print("GET Results:", results)     
        
        print("Retrieved IDs:", results["ids"])
        print("Retrieved Metadata:", results["metadatas"])

        print("Retrieved IDs:", results["ids"])
        print("Retrieved Metadata:", results["metadatas"])
        print("Retrieved Documents:", results["documents"])        

    else:

        print("Searching all applications")

        results = collection.query(
        query_texts=[question],
        n_results=collection.count()
        )

    print("\n====================")
    print("Question:", question)
    print("Document Count:", collection.count())
    print("Retrieved IDs:", results["ids"][0])
    print("====================\n")

    documents = results["documents"][0]

    if not documents:
        return {
            "success": False,
            "error": "No relevant documents found in ChromaDB."
        }

    ids = results.get("ids", [[]])[0]
    distances = results.get("distances", [[]])[0]

    context = "\n\n".join(documents)

    print("\n========== Retrieved Context ==========")
    print(context)
    print("=======================================\n")

    # -----------------------------
    # LLM Prompt
    # -----------------------------
    prompt = f"""
You are an Expert QA Automation Engineer and Business Analyst.

Use ONLY the retrieved context below.

=========================
Retrieved Context
=========================
{context}

=========================
User Question
=========================
{question}

Instructions:

1. Determine what the user is asking.

2. Based on the request:

- If the user asks for test cases:
  - Generate at least 20 comprehensive functional test cases.
  - Cover positive, negative, boundary, validation and error scenarios.
  - Use ONLY the retrieved context.
  - Do NOT invent requirements.

If the user asks for acceptance criteria:
- Extract every acceptance criterion from the retrieved context.
- Preserve the wording as closely as possible.
- Return them as a numbered list.
- Do not generate test cases.
- Do not summarize unless explicitly requested.

- If the user asks for a summary:
  - Return a concise summary.

- If the user asks a general question:
  - Answer using ONLY the retrieved context.

3. If the user explicitly mentions an application (e.g., PTA, Apart, SwagLabs, UltimateQA),
   answer ONLY from that application's context.

4. If the user does NOT mention any application,
   use ALL retrieved documents and include information from every retrieved application.return:

{{
    "task":"not_found",
    "summary":"No relevant information found.",
    "answer":"",
    "acceptance_criteria":[],
    "test_cases":[]
}}

Return ONLY valid JSON.

JSON Format:

{{
    "task":"answer|summary|acceptance_criteria|test_cases|not_found",
    "summary":"",
    "answer":"",
    "acceptance_criteria":[],
    "test_cases":[
        {{
            "Test Case ID":"TC001",
            "Module":"",
            "Title":"",
            "Precondition":"",
            "Test Data":"",
            "Steps":"Step1\\nStep2",
            "Expected Result":"",
            "Priority":"High",
            "Type":"Positive"
        }}
    ]
}}
"""
    print("Calling Groq...")
    print("API Key:", os.getenv("GROQ_API_KEY")[:10] + "...")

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

    except Exception as e:

        print("LLM Response")
        print(content)

    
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

