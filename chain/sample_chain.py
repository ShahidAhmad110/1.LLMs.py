from langchain_groq import ChatGroq
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser
from dotenv import load_dotenv
load_dotenv()



template = PromptTemplate(
    template="give me 5 interesting facts about {topic} ",
    input_variables=["topic"]
)
model = ChatGroq(model='llama-3.3-70b-versatile')

parser = StrOutputParser()

chain = template | model   | parser

result = chain.invoke({'topic': 'cricket'})
print(result)

print(chain.get_graph().print_ascii())