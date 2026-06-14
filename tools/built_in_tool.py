# from langchain_community.tools import DuckDuckGoSearchRun
# tool1 = DuckDuckGoSearchRun()
# result = tool1.invoke('FIFA 2026 state date?')
# print(result)

from langchain_community.tools import ShellTool
shell_tool = ShellTool()
result = shell_tool.invoke('whoami?')
print(result)