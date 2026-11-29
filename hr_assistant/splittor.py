from langchain_text_splitters import RecursiveCharacterTextSplitter
from hr_assistant import config

def split(doc):
    splitter = RecursiveCharacterTextSplitter(
        chunk_size=config.chunk_size,
        chunk_overlap=config.chunk_overlap
    )

    chunks = splitter.split_documents(doc)
    return chunks