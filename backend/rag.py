import faiss
import pickle
import numpy as np

from backend.model import model
from backend.gemini import ask_gemini


def search_documents(query, k=3):
    """Search the most relevant chunks."""

    # Load saved FAISS index
    index = faiss.read_index("backend/faiss_index/index.faiss")

    # Load saved chunks
    with open("backend/faiss_index/chunks.pkl", "rb") as file:
        chunks = pickle.load(file)

    # Convert user query into embedding
    query_embedding = model.encode([query], convert_to_numpy=True)

    query_embedding = np.array(query_embedding).astype("float32")

    # Search similar chunks
    distances, indices = index.search(query_embedding, k)

    # Store search results
    results = []

    for idx in indices[0]:
        results.append(chunks[idx])

    return results


# Test
# Test
if __name__ == "__main__":

    query = input("Ask a question: ")

    # Retrieve relevant chunks
    results = search_documents(query)

    # Send retrieved chunks to Gemini
    answer = ask_gemini(query, results)

    print("\nAnswer:\n")
    print(answer)