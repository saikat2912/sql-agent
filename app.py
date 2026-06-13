import os

from dotenv import load_dotenv

from langchain_openai import ChatOpenAI
from langchain_community.utilities import SQLDatabase
from langchain_community.agent_toolkits import create_sql_agent

load_dotenv()

db = SQLDatabase.from_uri(
    "mysql+pymysql://root:root123@localhost:3306/ecommerce"
)

llm = ChatOpenAI(
    model="deepseek/deepseek-chat-v3-0324",
    api_key=os.getenv("OPENROUTER_API_KEY"),
    base_url="https://openrouter.ai/api/v1",
    temperature=0
)

agent = create_sql_agent(
    llm=llm,
    db=db,
    agent_type="tool-calling",
    verbose=True
)

while True:
    question = input("\nAsk: ")

    if question.lower() == "quit":
        break

    result = agent.invoke({
        "input": question
    })

    print("\nAnswer:")
    print(result["output"])