from langchain_community.embeddings import JinaEmbeddings
from hr_assistant import config


def get_embedding():
    return JinaEmbeddings(model_name=config.Embedding_model) 


