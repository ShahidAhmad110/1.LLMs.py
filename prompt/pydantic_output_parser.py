from langchain_groq import ChatGroq
from langchain_core.output_parsers import PydanticOutputParser
from langchain_core.prompts import PromptTemplate
from dotenv import load_dotenv
from pydantic import BaseModel, Field
load_dotenv()

model = ChatGroq(model='llama-3.3-70b-versatile')

class Person(BaseModel):
    name: str = Field(description="Name of person")
    age: int = Field(gt= 18, description="Age of person")
    city: str = Field(description="City of person")

parser = PydanticOutputParser(pydantic_object=Person)

template = PromptTemplate(
    template="Generate name, age and city of the fictional person {place}\n {format_instructions} ",
    input_variables=['place'],
    partial_variables={'format_instructions':parser.get_format_instructions()}
)
#
# prompt = template.invoke({'place':'Pakistani'})
# result = model.invoke(prompt)
# final_result = parser.parse(result)
# print(final_result)

# by chain
chain = template | model | parser

result = chain.invoke({'place': 'Pakistani'})
print(result)