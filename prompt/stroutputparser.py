from langchain_groq import ChatGroq
from dotenv import load_dotenv
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser
load_dotenv()


model = ChatGroq(model='llama-3.3-70b-versatile')

template1 = PromptTemplate(
    template="write a detailed report on the {topic} ",
    input_variables=["topic"])

template2 = PromptTemplate(
    template="write 5 lines summary on the following {text} ",
    input_variables=["text"]
)

# prompt1 = template1.invoke({'topic': 'cricket'})
# result = model.invoke(prompt1)
# print(result.content)
#
# prompt2 = template2.invoke({'text': result.content})
# result1 = model.invoke(prompt2)
# print(result1.content)

# ***************************  string output parser by chain ***************************
parser = StrOutputParser()

chain = template1 | model | parser | template2 | model | parser
result = chain.invoke({'topic': 'cricket'})
print(result)

