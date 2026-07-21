from backend.upload import extract_text
from langchain_text_splitters import RecursiveCharacterTextSplitter

def create_chunks(pdf_path):

    text = extract_text(pdf_path)

    splitter = RecursiveCharacterTextSplitter(
        chunk_size=500,
        chunk_overlap=100
    )

    return splitter.split_text(text)