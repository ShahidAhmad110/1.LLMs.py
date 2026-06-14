from langchain_groq import ChatGroq
from langchain_core.output_parsers import StrOutputParser
from langchain_core.prompts import PromptTemplate
from langchain_core.runnables import RunnableSequence,RunnablePassthrough, RunnableBranch
from dotenv import load_dotenv

load_dotenv()


model = ChatGroq(model='llama-3.3-70b-versatile')

prompt1 = PromptTemplate(
    template="write a Detailed report about {topic} ",
    input_variables=["topic"],
)

parser = StrOutputParser()


prompt2 = PromptTemplate(
    template="explain the following report {text} ",
    input_variables=["text"],
)

report_gen_chain = RunnableSequence(prompt1, model, parser)

branch_chain = RunnableBranch(
    (lambda x: len(x.split()) > 300,prompt2 | model | parser),
    RunnablePassthrough())

final_chain = RunnableSequence(report_gen_chain, branch_chain)
result = final_chain.invoke({'topic': 'Russia VS Ukraine'})
print(result)
