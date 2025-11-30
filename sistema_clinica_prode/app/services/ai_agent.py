import os
from langchain_community.utilities import SQLDatabase
from langchain_community.agent_toolkits import create_sql_agent
from langchain_openai import ChatOpenAI
from app.core.config import get_settings

settings = get_settings()

# Initialize Database
# Note: We need a synchronous connection string for LangChain's SQLDatabase
# We'll construct it from settings but using pymysql or mysql-connector
SYNC_DB_URL = f"mysql+pymysql://{settings.DB_USER}:{settings.DB_PASSWORD}@{settings.DB_HOST}:{settings.DB_PORT}/{settings.DB_NAME}"

db = SQLDatabase.from_uri(SYNC_DB_URL)

# Initialize LLM
llm = ChatOpenAI(
    model="gpt-3.5-turbo",
    temperature=0,
    openai_api_key=settings.OPENAI_API_KEY
)

# Create Agent
agent_executor = create_sql_agent(
    llm=llm,
    db=db,
    agent_type="openai-tools",
    verbose=True
)

async def process_query(query: str) -> str:
    """
    Process a natural language query using the SQL Agent.
    """
    try:
        # We run the agent. It returns a dictionary with 'output'.
        response = await agent_executor.ainvoke({"input": query})
        return response["output"]
    except Exception as e:
        return f"Lo siento, hubo un error al procesar tu consulta: {str(e)}"
