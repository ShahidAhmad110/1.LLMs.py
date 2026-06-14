from langchain_openai import OpenAI

key = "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"

llm = OpenAI(api_key=key)

replay = llm.invoke("what is the capital of Pakistan")
print(replay)