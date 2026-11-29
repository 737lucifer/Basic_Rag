🤖 HR Assistant – Agentic RAG System

An AI-powered HR Assistant built using LangChain, Groq LLM, Jina Embeddings, and FAISS Vector Database. It allows employees to ask questions about company HR policies and receive relevant answers based on the provided HR documentation.

The system uses Retrieval-Augmented Generation (RAG) and a LangChain agent with a custom HR policy search tool to retrieve relevant information before generating answers.

🚀 Features
Document Loading: Loads HR policy documents from text files.
Text Splitting: Splits documents into smaller chunks using RecursiveCharacterTextSplitter.
Embeddings: Generates vector embeddings using Jina Embeddings.
Vector Database: Stores and retrieves document embeddings using FAISS.
Semantic Search: Retrieves the most relevant HR policy chunks based on user queries.
Agentic RAG: Uses a LangChain agent that can call an HR policy search tool.
LLM Integration: Uses Groq API for fast LLM inference.
Persistent Storage: Saves and loads FAISS indexes to avoid rebuilding embeddings every time.
🏗️ Architecture
                 ┌──────────────────────┐
                 │ HR Policy Documents   │
                 │     (hrPolicy.txt)    │
                 └──────────┬───────────┘
                            │
                            ▼
                 ┌──────────────────────┐
                 │   Document Loader    │
                 └──────────┬───────────┘
                            │
                            ▼
                 ┌──────────────────────┐
                 │    Text Splitter     │
                 │ (RecursiveCharacter) │
                 └──────────┬───────────┘
                            │
                            ▼
                 ┌──────────────────────┐
                 │    Jina Embeddings   │
                 └──────────┬───────────┘
                            │
                            ▼
                 ┌──────────────────────┐
                 │      FAISS DB        │
                 │   Vector Storage     │
                 └──────────┬───────────┘
                            │
                            ▼
                 ┌──────────────────────┐
                 │      Retriever       │
                 └──────────┬───────────┘
                            │
                            ▼
                 ┌──────────────────────┐
                 │ HR Policy Search Tool│
                 └──────────┬───────────┘
                            │
                            ▼
                 ┌──────────────────────┐
                 │   LangChain Agent    │
                 │     (LangGraph)      │
                 └──────────┬───────────┘
                            │
                            ▼
                 ┌──────────────────────┐
                 │       Groq LLM       │
                 └──────────┬───────────┘
                            │
                            ▼
                 ┌──────────────────────┐
                 │    HR Assistant      │
                 └──────────┬───────────┘
                            │
                            ▼
                 ┌──────────────────────┐
                 │    User Response     │
                 └──────────────────────┘

🛠️ Tech Stack
Technology	Purpose
Python	Programming language
LangChain	LLM application framework
LangGraph	Agent execution
Groq	LLM inference
Jina AI	Text embeddings
FAISS	Vector database
Python-dotenv	Environment variable management
📁 Project Structure
hr_assistant/
│
├── data/
│   ├── hrPolicy.txt
│   └── faiss_index/
│       ├── index.faiss
│       └── index.pkl
│
├── hr_assistant/
│   ├── __init__.py
│   ├── agent.py
│   ├── config.py
│   ├── doc_loader.py
│   ├── embeddings.py
│   ├── llm.py
│   ├── main.py
│   ├── pipeline.py
│   ├── splittor.py
│   ├── tools.py
│   └── vector_store.py
│
├── .env
├── .gitignore
├── requirements.txt
└── README.md

⚙️ Installation and Setup
1. Clone the repository
bash
git clone <your-repository-url>
cd hr_assistant

2. Create a virtual environment
bash
python -m venv basicrag


Activate the environment:

Windows:

bash
basicrag\Scripts\activate


Linux / macOS:

bash
source basicrag/bin/activate

3. Install dependencies
bash
pip install -r requirements.txt

4. Configure environment variables

Create a .env file in the project root directory.

env
GROQ_API_KEY=your_groq_api_key
JINA_API_KEY=your_jina_api_key


Get your API keys:

Groq: https://console.groq.com/
Jina AI: https://jina.ai/
5. Add HR policy document

Place your HR policy document inside:

text
data/hrPolicy.txt


The document should contain company HR policies such as:

Leave policies
Work-from-home policies
Probation period
Notice period
Employee reimbursement
Code of conduct
Holidays
Employee exit process
▶️ Run the Application

From the project root directory, execute:

bash
python -m hr_assistant.main


The application will:

Check API credentials.
Check whether a FAISS vector store already exists.
Load the existing vector store or create a new one.
Initialize the retriever.
Create the HR policy search tool.
Initialize the Groq-powered LangChain agent.
Answer employee questions.
💬 Example Questions
text
1. How many leaves do I get?

2. Can I work from home every day?

3. What is the notice period?

4. What is the probation period?

5. What is the reimbursement policy?

6. What is the employee exit process?

⚙️ Configuration

The application settings are maintained in config.py.

Parameter	Value	Description
chunk_size	500	Maximum chunk size
chunk_overlap	100	Overlapping characters
top_k	3	Number of retrieved chunks
Embedding_model	jina-embeddings-v5-omni-small	Embedding model
llm_model	openai/gpt-oss-120b	Groq model identifier
🔍 How It Works
1. Document Processing

The HR policy document is loaded using LangChain's TextLoader and split into smaller chunks.

2. Embedding Generation

Jina Embeddings converts document chunks into numerical vector representations.

3. Vector Storage

FAISS stores the generated vectors and enables efficient similarity-based retrieval.

4. Retrieval

When an employee asks a question, the retriever searches FAISS and returns the top 3 relevant document chunks.

5. Agentic Search

A custom search_hr_policy tool allows the LangChain agent to search the HR policy document.

6. Answer Generation

The Groq-powered LLM uses the retrieved context to generate a relevant response.

The system prompt instructs the assistant to search the HR policy before answering and avoid guessing when information is unavailable.

🔐 Security Notes
Never commit your .env file.
Keep API keys private.
Only load FAISS indexes from trusted sources because loading persisted indexes uses Python deserialization.
Ensure HR policy documents contain no unnecessary sensitive employee information.

Add the following to .gitignore:

gitignore
.env
__pycache__/
*.pyc
basicrag/
data/faiss_index/

🚧 Future Improvements
Support PDF and DOCX HR documents.
Build a Streamlit or FastAPI interface.
Add conversation memory.
Implement source citations for answers.
Support multiple HR policy documents.
Add authentication and role-based access control.
Add document update detection and automatic vector store rebuilding.
Deploy the application using Docker.
👨‍💻 Author

Developed as an AI-powered HR Assistant project using Agentic RAG and modern LLM technologies.

Built with ❤️ using LangChain, Groq, Jina AI, and FAISS.
