import os
#from langchain_community.chat_models import ChatOllama
from langchain_ollama import ChatOllama
from langchain.prompts import PromptTemplate
from dotenv import load_dotenv

load_dotenv()
OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")
#llm = ChatOpenAI(model="gpt-4o", api_key=OPENAI_API_KEY)
#llm=ChatOpenAI(model="gpt-4o", api_key=OPENAI_API_KEY)
llm = ChatOllama(model="mistral")
template = """
Explain the concept of "{concept}" at three levels:
1. Layman: Use a simple analogy or everyday example.
2. Intermediate: Explain for someone with basic technical knowledge.
3. Expert: Dive into technical details, equations, and edge cases.
"""

prompt = PromptTemplate(input_variables=["concept"], template=template)

def generate_explanations(concept: str) -> str:
    chain = prompt | llm
    return chain.invoke({"concept": concept})
