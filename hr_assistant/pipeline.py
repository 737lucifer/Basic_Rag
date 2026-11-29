
from hr_assistant import config
from hr_assistant.agent import create_hrAssist
from hr_assistant.doc_loader import doc_load
from hr_assistant.llm import get_llm
from hr_assistant.splittor import split
from hr_assistant.tools import create_search_tool

from hr_assistant.vector_store import (
    v_store,
    retrive,
    load_vc,
    save_vs,
    vector_store_exists,
)

def build_vs(path: str = config.doc_path):

    if vector_store_exists():
        print("Found vector store. Loading it...")
        return load_vc()

    print("No vector store found. Creating from scratch...")

    doc = doc_load()
    chunks = split(doc)

    vector_store = v_store(chunks)

    save_vs(vector_store)

    return vector_store

def build_hr_agent():
    config.check_api()
    vector_store = build_vs()
    retriver = retrive(vector_store)
    search_tool = create_search_tool(retriver)
    llm = get_llm()
    agent = create_hrAssist(llm,[search_tool])

    return agent

def ask_agent(agent,question:str)->str:
    res = agent.invoke({"messages":[{"role":"user","content":question}]})
    return res["messages"][-1].content