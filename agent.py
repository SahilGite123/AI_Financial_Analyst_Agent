from langchain_community.chat_models import ChatOllama
from langchain.agents import Tool, AgentExecutor, create_openai_functions_agent
from langchain import hub
from langchain.chains import RetrievalQA
from langchain_community.vectorstores import Chroma
from langchain_community.embeddings import HuggingFaceEmbeddings
from tools import get_stock_price, get_recent_news

def create_agent_executor():
    llm = ChatOllama(model="llama3:8b")

    tools = [
        Tool(name="get_stock_price", func=get_stock_price, description="..."),
        Tool(name="get_recent_news", func=get_recent_news, description="...")
    ]

    DB_DIRECTORY = "chroma_db"
    embeddings = HuggingFaceEmbeddings(model_name="all-MiniLM-L6-v2")
    db = Chroma(persist_directory=DB_DIRECTORY, embedding_function=embeddings)
    retriever = db.as_retriever()

    qa_chain = RetrievalQA.from_chain_type(llm=llm, chain_type="stuff", retriever=retriever)
    
    tools.append(
        Tool(name="financial_document_qa", func=qa_chain.run, description="...")
    )

    prompt = hub.pull("hwchase17/openai-functions-agent")
    agent = create_openai_functions_agent(llm, tools, prompt)
    agent_executor = AgentExecutor(agent=agent, tools=tools, verbose=True)
    
    return agent_executor