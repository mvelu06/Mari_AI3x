from pathlib import Path
import chromadb
import sys
import os

# Initialize ChromaDB
chroma_client = chromadb.PersistentClient(
    path=r"C:\RAG\RAG_TC_Generator\chroma_db"
)

try:
    chroma_client.delete_collection("Docs")
except:
    pass

collection = chroma_client.get_or_create_collection("Docs")


print("Current Directory:", os.getcwd())
print("Chroma Path:", os.path.abspath(r"C:\RAG\RAG_TC_Generator\chroma_db"))


# Folder containing documents
docs_folder = Path(r"C:\RAG\RAG_TC_Generator\Docs")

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

        # print(file_path.name)
        # print("Length:", len(text))
        # print(text[:200])
        # print("=" * 80)

        # collection.add(
        #     ids=[file_path.stem],
        #     documents=[text],
        #     metadatas=[{
        #     "source": str(file_path),
        #     "application": file_path.stem.lower()
        # }]
        # )

        print(f"✅ {file_path.name} added successfully!\n")        

        #print(list(docs_folder.glob("*.txt")))

    except Exception as e:
        print(f"❌ Error reading {file_path.name}: {e}")

        print("\nDocument Count:", collection.count())
        print("IDs:", collection.get()["ids"])

        print("\nMetadata:")
    for metadata in collection.get()["metadatas"]:
        print(metadata)

        print("\n=== Verification ===")
        print("Collections:", [c.name for c in chroma_client.list_collections()])

try:
    test_collection = chroma_client.get_collection("Docs")
    print("Document Count:", test_collection.count())
except Exception as e:
    print("Error:", e)

    import sys
import chromadb

print("Python executable:", sys.executable)
print("Python version:", sys.version)
print("ChromaDB version:", chromadb.__version__)