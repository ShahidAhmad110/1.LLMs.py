from langchain_groq import ChatGroq
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import JsonOutputParser
from dotenv import load_dotenv

load_dotenv()

model = ChatGroq(model='llama-3.3-70b-versatile')

parser = JsonOutputParser()

template = PromptTemplate(
    template="give me name, age, and city address of a fictional person \n {format_instructions}",
    input_variables=[],
    partial_variables={'format_instructions':parser.get_format_instructions()}
)

# prompt = template.format()
# result = model.invoke(prompt)
#
# final_result = parser.parse(result.content)
# print(final_result)

# ****************** Do by help of Chain **************
chain = template | model | parser
result = chain.invoke({})
print(result)