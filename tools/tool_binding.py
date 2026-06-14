from langchain_core.tools import tool
from langchain_groq import ChatGroq
from dotenv import load_dotenv
load_dotenv()

@tool
def multiply(a:int, b:int) -> int:
    """multiply two numbers"""
    return a * b

llm = ChatGroq(model='llama-3.3-70b-versatile')
result = llm.bind_tools([multiply])
print(result.invoke('hi how are you'))
print(result.invoke('can you multiply 3 with 10?').tool_calls[0]['args'])
