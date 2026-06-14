from langchain_groq import ChatGroq
# from langchain.output_parsers.structured import StructuredOutputParser, ResponseSchema
from langchain_core.prompts import PromptTemplate
from langchain.output_parsers import StructuredOutputParser, ResponseSchema
from dotenv import load_dotenv

load_dotenv()

model = ChatGroq(model='llama-3.3-70b-versatile')


schema = [
    ResponseSchema(name='fact_1', description='fact 1 about the topic '),
    ResponseSchema(name='fact_2', description='fact 2 about the topic '),
    ResponseSchema(name='fact_3', description='fact 3 about the topic ')
]

parser = StructureeOutputParser.from_response_schema(schema)

template = PromptTemplate(
    template='give 3 fact about the {topic} \n {format_instructions}',
    input_variables=['topic'],
    partial_variables={'format_instructions': parser.get_format_instructions()}
)

chain = template | model | parser

result = chain.invoke({'topic':'cricket'})
print(result)


