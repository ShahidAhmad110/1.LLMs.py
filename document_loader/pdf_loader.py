from langchain_community.document_loaders import PyPDFLoader
from langchain_groq import ChatGroq
from langchain_core.output_parsers import StrOutputParser
from dotenv import load_dotenv
from langchain_core.prompts import PromptTemplate
load_dotenv()

loader = PyPDFLoader("../Arfa.pdf")
docs = loader.load()

model = ChatGroq(model='llama-3.3-70b-versatile')

prompt = PromptTemplate(
    template=" explain the following all topic with details \n {topic}",
    input_variables=['topic'],
)
parser = StrOutputParser()

chain = prompt | model | parser

result = chain.invoke({'topic': docs[3].page_content})

print(result)


# print(len(docs))
# print(docs[0].page_content)
# print(docs[1].metadata)

