from langchain_groq import ChatGroq
from langchain_core.output_parsers import StrOutputParser
from langchain_core.prompts import PromptTemplate
from dotenv import load_dotenv
load_dotenv()



prompt1 = PromptTemplate(
    template="generate a detailed report on {topic}\n",
    input_variables=["topic"]
)

prompt2 = PromptTemplate(
    template="generate a 5 facts on {text}\n",
    input_variables=["text"]
)

model = ChatGroq(model='llama-3.3-70b-versatile')

parser = StrOutputParser()

chain = prompt1 | model | parser | prompt2 | model | parser

result = chain.invoke({'topic': 'cricket'})
print(result)


chain.get_graph().print_ascii()