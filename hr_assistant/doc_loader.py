from langchain_community.document_loaders import TextLoader
from hr_assistant import config

def doc_load(file_path = config.doc_path):
    """this method is to load the document"""
    loader = TextLoader(file_path,encoding="utf-8")
    return loader.load()
