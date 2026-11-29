from langchain.agents import create_agent 
from hr_assistant import config

def create_hrAssist(llm,tools):
    return create_agent(model=llm,tools=tools,system_prompt=config.system_prompt)