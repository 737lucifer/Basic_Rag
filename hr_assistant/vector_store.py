
from langchain_community.vectorstores import FAISS
from hr_assistant import config, embeddings
import os


def v_store(chunks):
    embedding_model = embeddings.get_embedding()
    return FAISS.from_documents(chunks, embedding_model)


def save_vs(vector_store, path: str = config.vec_path):
    vector_store.save_local(path)


def load_vc(path: str = config.vec_path):
    model = embeddings.get_embedding()

    return FAISS.load_local(
        path,
        model,
        allow_dangerous_deserialization=True
    )


def vector_store_exists(path: str = config.vec_path) -> bool:
    return (
        os.path.exists(os.path.join(path, "index.faiss"))
        and
        os.path.exists(os.path.join(path, "index.pkl"))
    )


def retrive(vector_store, k: int = config.top_k):
    return vector_store.as_retriever(
        search_kwargs={"k": k}
    )
