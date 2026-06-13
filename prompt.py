from langchain_core.prompts import ChatPromptTemplate

sql_prompt = ChatPromptTemplate.from_template("""
You are an expert PostgreSQL developer.

Convert the user's request into SQL.

Rules:
1. Return SQL query.
2. Explain the query.
3. Use PostgreSQL syntax.
4. Assume standard ecommerce schema.

User Request:
{question}
""")