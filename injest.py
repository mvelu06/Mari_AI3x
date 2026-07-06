from pathlib import Path
import chromadb

# Initialize ChromaDB
client = chromadb.PersistentClient(path="./chroma_db")
collection = client.get_or_create_collection("Docs")

# Folder containing documents
docs_folder = Path(r"C:\Users\MariyappaVelu\Downloads\AI_Testing\AITesterBlueprint3x\Docs")

# Read all .txt files
for file_path in docs_folder.glob("*.txt"):
    try:
        with open(file_path, "r", encoding="utf-8") as file:
            text = file.read()

        print(f"Reading: {file_path.name}")
        print(f"Length: {len(text)}")

        collection.add(
            ids=[file_path.stem],  # Uses filename without extension as ID
            documents=[text],
            metadatas=[{"source": str(file_path)}]
        )

        print(f"✅ {file_path.name} added successfully!\n")

    except Exception as e:
        print(f"❌ Error reading {file_path.name}: {e}")