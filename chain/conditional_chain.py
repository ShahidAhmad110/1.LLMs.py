from langchain_groq import ChatGroq
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser, PydanticOutputParser
from langchain_core.runnables import RunnableBranch, RunnableLambda
from pydantic import BaseModel, Field
from typing import Literal
from dotenv import load_dotenv

load_dotenv()

model = ChatGroq(model="llama-3.3-70b-versatile")

class Feedback(BaseModel):
    sentiment: Literal["positive", "negative"] = Field(description="sentiment of feedback")

parser2 = PydanticOutputParser(pydantic_object=Feedback)

prompt1 = PromptTemplate(
    template="""
Classify the sentiment of the following feedback. Feedback: {feedback} {format_instruction}""",
    input_variables=["feedback"],
    partial_variables={
        "format_instruction": parser2.get_format_instructions()})

classifier_chain = prompt1 | model | parser2

prompt2 = PromptTemplate(
    template="Write an appropriate response to this positive feedback: {feedback}",
    input_variables=["feedback"])

prompt3 = PromptTemplate(
    template="Write an appropriate response to this negative feedback: {feedback}",
    input_variables=["feedback"])

str_parser = StrOutputParser()

branch_chain = RunnableBranch(
    (lambda x: x.sentiment == "positive", prompt2 | model | str_parser),
    (lambda x: x.sentiment == "negative", prompt3 | model | str_parser),
    RunnableLambda(lambda x: "Could not determine sentiment"))

chain = classifier_chain | branch_chain

result = chain.invoke({"feedback": "this is a bad phone"})

print(result)