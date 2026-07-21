from backend.model import model
from backend.chunk import create_chunks

def create_embeddings(pdf_path):

    chunks = create_chunks(pdf_path)

    embeddings = model.encode(
        chunks,
        convert_to_numpy=True
    )

    return chunks, embeddings