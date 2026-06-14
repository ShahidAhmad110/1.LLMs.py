
from langchain_groq import ChatGroq
from dotenv import load_dotenv

load_dotenv()

model = ChatGroq(model='llama-3.3-70b-versatile',temperature=0, max_tokens=100)
responses = model.invoke("write same thing about Peshawar")
print(responses.content)
