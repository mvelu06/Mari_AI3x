import chromadb

client = chromadb.PersistentClient(path="./chroma_db")

collection = client.get_collection("documents")

print("Document count:", collection.count())

results = collection.get()

print("\nIDs:")
print(results["ids"])

print("\nDocuments:")
for i, doc in enumerate(results["documents"]):
    print(f"\nDocument {i+1} ({results['ids'][i]}):")
    print("-" * 50)
    print(doc)