import os
import pickle
import faiss
import numpy as np

from backend.embeddings import create_embeddings


def create_index(pdf_path):
    """Create FAISS index and save it."""

    # Get chunks and embeddings
    chunks, embeddings = create_embeddings(pdf_path)

    # FAISS works with float32
    embeddings = np.array(embeddings).astype("float32")

    # Get embedding size (384 for MiniLM)
    dimension = embeddings.shape[1]

    # Create FAISS index
    index = faiss.IndexFlatL2(dimension)

    # Store all embeddings
    index.add(embeddings)

    # Create folder if it doesn't exist
    os.makedirs("backend/faiss_index", exist_ok=True)

    # Save FAISS index
    faiss.write_index(index, "backend/faiss_index/index.faiss")

    # Save chunks
    with open("backend/faiss_index/chunks.pkl", "wb") as file:
        pickle.dump(chunks, file)

    print("Documents Indexed Successfully!")
    print(f"Total Chunks: {len(chunks)}")


# Test
if __name__ == "__main__":

    pdf_path = "backend/documents/test.pdf"

    create_index(pdf_path)