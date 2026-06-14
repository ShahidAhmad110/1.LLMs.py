from langchain_groq import ChatGroq
from langchain_core.messages import SystemMessage, HumanMessage,AIMessage
from dotenv import load_dotenv


load_dotenv()

model = ChatGroq(model='llama-3.3-70b-versatile')
chat_history = [SystemMessage(content="your So Helpful ")]

while True:
    user_input = input("You: ")
    chat_history.append(HumanMessage(content=user_input))
    if user_input == "exit":
        print("Goodbye!")
        break

    result = model.invoke(chat_history)
    chat_history.append(AIMessage(content= result.content))
    print(f"AI: {result.content}")

print(chat_history)


