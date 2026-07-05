import os
import json
import chromadb
from groq import Groq
from openpyxl import Workbook

# -----------------------------
# Initialize Groq
# -----------------------------
client = Groq(
    api_key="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"
    #os.getenv("GROQ_API_KEY")  # Set your API key as an environment variable""
)

# -----------------------------
# Connect to ChromaDB
# -----------------------------
chroma_client = chromadb.PersistentClient(path="./chroma_db")
collection = chroma_client.get_collection("Docs")

# -----------------------------
# Get User Question
# -----------------------------
question = input("Ask your question: ")

# -----------------------------
# Retrieve Relevant Documents
# -----------------------------
results = collection.query(
    query_texts=[question],
    n_results=3
)

context = "\n\n".join(results["documents"][0])

# -----------------------------
# Prompt
# -----------------------------
prompt = f"""
You are an Expert QA Automation Engineer.

Generate comprehensive functional test cases ONLY from the context below.

Context:
{context}

User Request:
{question}

Instructions:
- Return ONLY valid JSON.
- Do NOT use markdown.
- Do NOT add explanations.
- Generate as many relevant test cases as possible.

JSON Format:

[
  {{
    "Test Case ID": "TC001",
    "Module": "",
    "Title": "",
    "Precondition": "",
    "Test Data": "",
    "Steps": "Step1\\nStep2\\nStep3",
    "Expected Result": "",
    "Priority": "High",
    "Type": "Positive"
  }}
]
"""

# -----------------------------
# Call Groq
# -----------------------------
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

# -----------------------------
# Parse JSON
# -----------------------------
try:
    test_cases = json.loads(content)
except json.JSONDecodeError:
    print("Model did not return valid JSON.")
    print(content)
    exit()

# -----------------------------
# Create Excel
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

# Write headers
for col, header in enumerate(headers, start=1):
    ws.cell(row=1, column=col).value = header

# Write test cases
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

# -----------------------------
# Save Excel
# -----------------------------
output_file = "Generated_Test_Cases.xlsx"
wb.save(output_file)

print(f"\n✅ Test cases generated successfully!")
print(f"📄 Excel file saved as: {output_file}")