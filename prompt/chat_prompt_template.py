from langchain_core.prompts import ChatPromptTemplate

chat_template = ChatPromptTemplate([
    ("system", "You are a helpful {domain} expert"),
    ("human", "Explain in sample terms what is {topic}")])

result = chat_template.invoke({'domain': 'cricket', 'topic': 'batsman'})
print(result)


