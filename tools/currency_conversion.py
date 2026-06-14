from langchain_groq import ChatGroq
from langchain_core.messages import HumanMessage
from langchain_core.tools import tool, InjectedToolArg
import requests
from typing import Annotated
from dotenv import load_dotenv
load_dotenv()


@tool
def get_conversion_factor(base_currency: str, target_currency: str) -> float:
  """
  This function fetches the currency conversion factor between a given base currency and a target currency
  """
  url = f'https://v6.exchangerate-api.com/v6/c754eab14ffab33112e380ca/pair/{base_currency}/{target_currency}'

  response = requests.get(url)

  return str(response.json())
print(get_conversion_factor.invoke({'base_currency':'INR','target_currency': 'PKR'}))

@tool
def convert(base_currency_value: int, conversion_rate: Annotated[float, InjectedToolArg]) -> float:
  """
  given a currency conversion rate this function calculates the target currency value from a given base currency value
  """

  return base_currency_value * conversion_rate

print(convert.invoke({'base_currency_value':10, 'conversion_rate':85.16}))

llm = ChatGroq(model='llama-3.3-70b-versatile')
llm_with_tools = llm.bind_tools([get_conversion_factor, convert])

message = [HumanMessage("can you convert factor between USD and PKR, and base on that can you convert the 10 USD to PKR")]
print(message)

ai_message = llm_with_tools.invoke(message)
print(ai_message.tool_calls)

for tool_call in ai_message.tool_calls:
     if tool_call ['name'] == 'get_conversion_factor':
        tool_message1 = get_conversion_factor.invoke(tool_call)
        message.append(tool_message1)
        print(f"***************{tool_message1}**************")

     if tool_call ['name'] == 'convert':
         tool_call ['args']['conversion_rate'] = conversion_rate
         tool_message2 = convert.invoke(tool_call)
         message.append(tool_message2)
