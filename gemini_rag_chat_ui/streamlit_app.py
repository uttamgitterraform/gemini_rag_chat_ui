import streamlit as st
import requests

st.title("💬 Gemini RAG Chatbot")

query = st.text_input("Ask something:")

if query:
    res = requests.get("http://backend:8000/ask", params={"question": query})
    st.write("**Answer:**", res.json().get("answer"))