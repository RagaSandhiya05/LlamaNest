from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_ollama import OllamaLLM
import streamlit as st

st.set_page_config(
    page_title="LlamaNest — Local AI Chatbot",
    page_icon="🦙"
)

st.title("🦙 LlamaNest — Local AI Chatbot")

input_txt = st.text_input("Please enter your queries here...")

prompt = ChatPromptTemplate.from_messages(
    [
        ("system", "You are a helpful AI assistant."),
        ("user", "User query: {query}")
    ]
)

llm = OllamaLLM(model="llama3.2:3b")

output_parser = StrOutputParser()

chain = prompt | llm | output_parser

if input_txt:
    response = chain.invoke({"query": input_txt})
    st.write(response)