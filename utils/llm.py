from langchain_groq import ChatGroq

def get_llm():
    return ChatGroq(
        model="llama3.1:8b",
        temperature=0.2,
        max_tokens=1000,
        top_p=0.9,
        echo=False,
        stop=None,
    )