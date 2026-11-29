import os
from dotenv import load_dotenv

load_dotenv()

groq_key=os.getenv("GROQ_API_KEY")
jina_key=os.getenv("JINA_API_KEY")

#define path data/vector store

doc_path = os.path.join("data","hrPolicy.txt")

vec_path = os.path.join("data","faiss_index")

#Embedding model name
Embedding_model = "jina-embeddings-v5-omni-small"
llm_model = "openai/gpt-oss-120b"


chunk_size = 500
chunk_overlap = 100


system_prompt= """ 
    
    You are a friendly HR assistant working for Acme Crop. 
    Always use the search_hr_policy tool to look up 
    facts before answering. 
    If the answer isn't in the search results, say you don't know "
    instead of guessing."
    """

top_k = 3

def check_api()->None:
    "check api key is there or not"
    if not groq_key:
        raise ValueError("Groq key not  found")
    if not jina_key:
        raise ValueError("Jina key not found")