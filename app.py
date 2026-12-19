import os
import chainlit as cl
from dotenv import load_dotenv
from langchain_groq import ChatGroq
from rag import search_documents

load_dotenv()

llm = ChatGroq(
    api_key=os.getenv("GROQ_API_KEY"),
    model="openai/gpt-oss-20b",
    temperature=0
)