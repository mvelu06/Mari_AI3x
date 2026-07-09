import chromadb

client = chromadb.PersistentClient(path="./chroma_db")

collection = client.get_collection("Docs")

question = input("Ask your question: ")

results = collection.query(
    query_texts=[question],
    n_results=5
)

print("\nSearch Results:")
print(results["documents"])