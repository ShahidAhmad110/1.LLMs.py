from langchain_groq import ChatGroq
from langchain_core.output_parsers import StrOutputParser
from langchain_core.prompts import PromptTemplate
from langchain_core.runnables import RunnableSequence
from dotenv import load_dotenv

load_dotenv()


model = ChatGroq(model='llama-3.3-70b-versatile')

prompt1 = PromptTemplate(
    template="write a joke about {topic} ",
    input_variables=["topic"],
)

parser = StrOutputParser()


prompt2 = PromptTemplate(
    template="explain the following joke {text} ",
    input_variables=["text"],
)

chain = RunnableSequence(prompt1, model, parser, prompt2, model, parser)
result = chain.invoke({'topic':'cricket'})
print(result)
