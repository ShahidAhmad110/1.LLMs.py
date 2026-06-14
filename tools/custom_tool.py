#  Custom Tools
# from langchain_community.tools import tool
#
# @tool
# def multiply(a: int, b: int) -> int:
#     """ multiply two numbers """
#     return a * b
#
# result = multiply.invoke({'a': 5, 'b':3})
# print(result)
# print(multiply.name)
# print(multiply.__doc__)
# print(multiply.description)
# print(multiply.args)

#
# print(multiply.args_schema.model_json_schema())


# Method 2 - Using StructuredTool
# from langchain_core.tools import StructuredTool
# from pydantic import BaseModel, Field
#
# class multiplyInput(BaseModel):
#     a: int = Field(required=True, description="the first number to add")
#     b: int = Field(required=True,description="the second number to add")
#
# def multiply_fun(a: int, b: int) -> int:
#     """multiply the two numbers"""
#     return a*b
#
# multiply_tool = StructuredTool(
#     func=multiply_fun,
#     description="multiply two numbers",
#     name="multiply",
#     args_schema=multiplyInput,
# )
#
# result = multiply_tool.invoke({'a': 5, 'b':3})
# print(result)
# print(multiply_tool.name)
# print(multiply_tool.__doc__)
# print(multiply_tool.args)

#  Using BaseTool Class

# from langchain.tools import BaseTool
# from typing import Type
# from pydantic import BaseModel,Field
#
# class MultiplyInput(BaseModel):
#     a: int = Field(required=True, description="The first number to add")
#     b: int = Field(required=True, description="The second number to add")
#
# class MultiplyTool(BaseTool):
#     name: str = "multiply"
#     description: str = "Multiply two numbers"
#
#     args_schema: Type[BaseModel] = MultiplyInput
#
#     def _run(self, a: int, b: int) -> int:
#         return a * b
#
# multiply_tool = MultiplyTool()
#
# result = multiply_tool.invoke({'a':3, 'b':3})
#
# print(result)
# print(multiply_tool.name)
# print(multiply_tool.description)

# print(multiply_tool.args)

# Tool Kits

from langchain_core.tools import tool

# Custom tools
@tool
def add(a: int, b: int) -> int:
    """Add two numbers"""
    return a + b

@tool
def multiply(a: int, b: int) -> int:
    """Multiply two numbers"""
    return a * b

class MathToolkit:
    def get_tools(self):
        return [add, multiply]


toolkit = MathToolkit()
tools = toolkit.get_tools()

for tool in tools:
    print(tool.name, "=>", tool.description)

