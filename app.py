import streamlit as st
from langchain_groq import ChatGroq
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser
import os
from dotenv import load_dotenv
load_dotenv()



llm=ChatGroq(model_name="openai/gpt-oss-120b",api_key=os.getenv("GROQ_API_KEY"))

prompt=PromptTemplate.from_template("""
    You are a helpful agent which help user in answering its questions and please respond with proper facts and figures for the user question.
    Question:{question}

    Answer:
 """)

def generate_response(question):

    chain= prompt | llm | StrOutputParser()
    response=chain.invoke({"question":question})

    return response


st.title("Basic Chatbot")

st.write("Go a head and ask your question")
user_input=st.text_input("you:")

if user_input:
    answer=generate_response(user_input)
    st.write(answer)
else:
    st.write("Please enter your question")
