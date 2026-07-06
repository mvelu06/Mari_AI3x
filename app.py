from fastapi import FastAPI
from pydantic import BaseModel
from rag import generate_test_cases
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import FileResponse
import os

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)
    
class Question(BaseModel):
    question: str


@app.post("/ask")
def ask(data: Question):
    return generate_test_cases(data.question)

@app.get("/download")
def download_excel():
    file_path = "Generated_Test_Cases.xlsx"

    if os.path.exists(file_path):
        return FileResponse(
            path=file_path,
            filename="Generated_Test_Cases.xlsx",
            media_type="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet"
        )

    return {"error": "Excel file not found"}