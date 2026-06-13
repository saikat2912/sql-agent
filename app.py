from dotenv import load_dotenv
import os

from langchain_openai import ChatOpenAI
from prompt import sql_prompt

load_dotenv()

llm = ChatOpenAI(
    model="deepseek/deepseek-chat-v3-0324",
    api_key=os.getenv("OPENROUTER_API_KEY"),
    base_url="https://openrouter.ai/api/v1",
    temperature=0
)

chain = sql_prompt | llm

question = input("Ask SQL Question: ")

response = chain.invoke({
    "question": question
})

print(response.content)