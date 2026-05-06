from langchain_groq import ChatGroq
from langchain_community.utilities import SQLDatabase
from langchain_community.agent_toolkits import create_sql_agent
from dotenv import load_dotenv
import os

load_dotenv()

def create_agent():
    # Database connect karo
    db = SQLDatabase.from_uri("sqlite:///sales.db")
    
    # Groq LLM setup
    llm = ChatGroq(
        model="llama-3.3-70b-versatile",
        api_key=os.getenv("GROQ_API_KEY"),
        temperature=0
    )
    
    # SQL Agent banao
    agent = create_sql_agent(
        llm=llm,
        db=db,
        verbose=True,
        handle_parsing_errors=True
    )
    
    return agent

if __name__ == "__main__":
    from database import create_sample_db
    create_sample_db()
    
    agent = create_agent()
    print("SQL Generator Ready!")
    
    while True:
        question = input("\nTu: ")
        if question == "exit":
            break
        result = agent.invoke(question)
        print(f"Answer: {result['output']}")
