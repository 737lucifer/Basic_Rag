from langchain_groq import ChatGroq
from hr_assistant import config

def get_llm():
    return ChatGroq(model=config.llm_model,temperature=0)