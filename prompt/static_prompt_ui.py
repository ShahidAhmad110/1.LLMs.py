from langchain_groq import ChatGroq
import streamlit as st
from dotenv import load_dotenv

load_dotenv()


model = ChatGroq(model='llama-3.3-70b-versatile')

st.header("Research Tools")

user_input = st.text_input("Enter your Prompt ")

if st.button("Submit"):
    result = model.invoke(user_input)
    st.write(result.content)

