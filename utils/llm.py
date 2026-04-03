from langchain_groq import ChatGroq
from dotenv import load_dotenv
import os

load_dotenv()

os.environ["GROQ_API_KEY"] = os.getenv("GROQ_API_KEY")

def get_llm():
    return ChatGroq(
        model="qwen/qwen3-32b",
        temperature=0.2,
        max_tokens=1000,
        top_p=0.9,
        stop=None,
    )