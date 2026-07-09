import chromadb

client = chromadb.PersistentClient(
    path=r"C:\RAG\RAG_TC_Generator\chroma_db"
)

collections = client.list_collections()

print("Collections:", [c.name for c in collections])

for c in collections:
    print(f"{c.name}: {client.get_collection(c.name).count()} documents")

    import sys
import chromadb

print("Python executable:", sys.executable)
print("Python version:", sys.version)
print("ChromaDB version:", chromadb.__version__)