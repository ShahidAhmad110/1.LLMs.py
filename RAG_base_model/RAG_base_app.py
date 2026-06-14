from youtube_transcript_api import YouTubeTranscriptApi
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_core.prompts import PromptTemplate
from langchain_core.runnables import RunnableParallel, RunnablePassthrough, RunnableLambda
from langchain_core.output_parsers import StrOutputParser
from langchain_huggingface import HuggingFaceEmbeddings
from langchain_chroma import Chroma
from langchain_groq import ChatGroq
from dotenv import load_dotenv


load_dotenv()


video_id = "qYNweeDHiyU"

try:
    api = YouTubeTranscriptApi()

    transcript = api.fetch(video_id)

    text = " ".join(chunk.text for chunk in transcript)
    print(text)

except Exception as e:
    print("Error:", e)

splitter = RecursiveCharacterTextSplitter(chunk_size=1000,chunk_overlap=100)
chunks = splitter.create_documents([text])
print(len(chunks))
print("******************************************************************************************")
embeddings = HuggingFaceEmbeddings(
    model_name="sentence-transformers/all-MiniLM-L6-v2")

vector_store = Chroma.from_documents(chunks, embeddings)

# result = vector_store.get(ids=["2436bdb8-3f5f-49c6-8915-0c654c888700"],include=["embeddings"])

# print(result["embeddings"])

retriever = vector_store.as_retriever(search_type="similarity",search_kwargs={"k": 4})
print(retriever)

retriever_result = retriever.invoke('What is machine learning?')
for i, res in enumerate(retriever_result):
    print("Examples # ", i + 1)
    print(res)


llm = ChatGroq(model='llama-3.3-70b-versatile')


prompt = PromptTemplate(
    template="""
      You are a helpful assistant.
      Answer ONLY from the provided transcript context.
      If the context is insufficient, just say you don't know.

      {context}
      Question: {question}
    """,
    input_variables = ['context', 'question']
)

question          = "is the topic of nuclear fusion discussed in this video? if yes then what was discussed"
retrieved_docs    = retriever.invoke(question)

print(retrieved_docs)

context_text = " \n\n ".join(doc.page_content for doc in retrieved_docs)
print(context_text)

final_prompt = prompt.invoke({"context": context_text, "question": question})
print(final_prompt)

answer = llm.invoke(final_prompt)
print(answer.content)

def format_docs(retrieved_docs):
    context_text = " \n\n ".join(doc.page_content for doc in retrieved_docs)
    return print(context_text)


parallel_chain = RunnableParallel({
    'context': retriever | RunnableLambda(format_docs),
    'question': RunnablePassthrough()
})

parallel_chain.invoke('who is Demis')


parser = StrOutputParser()
main_chain = parallel_chain | prompt | llm | parser
main_chain.invoke('Can you summarize the video')


#
# from youtube_transcript_api import YouTubeTranscriptApi
# from langchain_core.output_parsers import StrOutputParser
# from langchain_core.prompts import PromptTemplate
# from langchain_core.runnables import RunnableParallel, RunnablePassthrough, RunnableLambda
# from langchain_groq import ChatGroq
# from langchain_text_splitters import RecursiveCharacterTextSplitter
# from dotenv import load_dotenv
# from langchain_chroma import Chroma
# from langchain_huggingface import HuggingFaceEmbeddings
#
#
#
# load_dotenv()
#
#
# video_id = "0Tch0N5nsRU"
#
# try:
#     api = YouTubeTranscriptApi()
#     transcript = api.fetch(video_id)
#
#     text = " ".join(chunk.text for chunk in transcript)
#     print(text)
#
# except:
#     print("No transcript found")
#
# splitter = RecursiveCharacterTextSplitter(chunk_size=1000, chunk_overlap=100)
# chunks = splitter.create_documents([text])
# print(chunks)
#
# embedding = HuggingFaceEmbeddings(
#     model_name="sentence-transformers/all-MiniLM-L6-v2")
#
# vector_store = Chroma.from_documents(chunks, embedding)
# num_of_vectors = vector_store.get()
# print(len(num_of_vectors))
#
#
# retriever = vector_store.as_retriever(search_type="similarity",search_kwargs={"k": 4})
# print(retriever)
#
# retriever_result = retriever.invoke('What is Artificial Intelligence?')
# print(retriever_result)
# for i, res in enumerate(retriever_result):
#     print("Examples # ", i + 1)
#     print(res)
#
#
# llm = ChatGroq(model='llama-3.3-70b-versatile')
#
# prompt = PromptTemplate(
#     template="""
#       You are a helpful assistant.
#       Answer ONLY from the provided transcript context.
#       If the context is insufficient, just say you don't know.
#
#       {context}
#       Question: {question}
#     """,
#     input_variables = ['context', 'question']
# )
#
# question          = "is the topic of mechain learning discussed in this video? if yes then what was discussed"
# retrieved_docs    = retriever.invoke(question)
#
#
# print(retrieved_docs)
#
# context_text = "".join(doc.page_content for doc in retrieved_docs)
# print("****************************************************************************************************************")
# print(f"Context: {context_text}")
#
# final_prompt = prompt.invoke({"context": context_text, "question":question})
# print(final_prompt)
#
# def format_doc(retrieved_docs):
#     context_text = "".join(doc.page_content for doc in retrieved_docs)
#     return context_text
#
# parallel_chain = RunnableParallel({
#     'context': retriever | RunnableLambda(format_doc),
#     'question': RunnablePassthrough()
# })
#
#
#
# result = parallel_chain.invoke('who is alim turing?')
# print(result)
# print("********************************************* Parallel Chain ****************************************************")
# parser = StrOutputParser
#
# main_chain = parallel_chain | prompt | llm | parser
# main_chain.invoke('Can you summarize the video')
