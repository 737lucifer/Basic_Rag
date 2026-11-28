import os
from dotenv import load_dotenv
from langchain_community.document_loaders import TextLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_community.embeddings import JinaEmbeddings
from langchain_community.vectorstores import FAISS
from langchain_core.prompts import ChatPromptTemplate
from langchain_groq import ChatGroq
from langchain.agents import create_agent 
from langchain_core.output_parsers import StrOutputParser   
load_dotenv()
groq_key = os.getenv("GROQ_API_KEY")
jina_key = os.getenv("JINA_API_KEY")

doc_path = os.path.join("data/hrPolicy.txt")

load_doc = TextLoader(doc_path,encoding="utf-8")

doc = load_doc.load()

print("data loaded")

split = RecursiveCharacterTextSplitter(chunk_size=500, chunk_overlap=100)

chunks = split.split_documents(doc)


embeddings = JinaEmbeddings(model_name="jina-embeddings-v5-omni-small")

vec_store = FAISS.from_documents(
    chunks,
    embeddings
)

llm = ChatGroq(
    model="openai/gpt-oss-120b",
    temperature=0
)
# print("stoed, total are: ",vec_store.index.ntotal)

query = "how many leaves does an employ gets"

# match = vec_store.similarity_search(query,k=3)


# for i in match:
#     print(i.page_content,end ="="*10)

prompt = ChatPromptTemplate.from_template(
    """
    You are an HR assistant.

    Answer the following question and context:
    {question},
    {context}
    """
)

parse = StrOutputParser()
question = "how many does an individual gets"
context = vec_store.similarity_search(query=question,k=3)
context_text = "\n\n".join(
    doc.page_content for doc in context
)
chain = prompt|llm|parse 

res = chain.invoke({'question':question,'context':context_text})

print(res)