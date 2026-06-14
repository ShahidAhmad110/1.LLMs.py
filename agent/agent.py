from langchain_core.tools import tool
from langchain_groq import ChatGroq
from langchain_community.tools import DuckDuckGoSearchRun
from dotenv import load_dotenv
from langchain.agents import create_agent
import requests
load_dotenv()


search_tool = DuckDuckGoSearchRun()

@tool
def get_weather_data(city: str)-> str:
    """
      This function fetches the current weather data for a given city
      """
    url = f'https://api.weatherstack.com/current?access_key=4d1d8ae207a8c845a52df8a67bf3623e&query={city}'
    response = requests.get(url)
    return response.json()

llm = ChatGroq(model='llama-3.3-70b-versatile')


agent = create_agent(model=llm,tools=[search_tool, get_weather_data])

response = agent.invoke({"messages": [{"role": "user","content":"Find the capital of Peshawar KPK , then find its current weather condition"}]})

print(response)