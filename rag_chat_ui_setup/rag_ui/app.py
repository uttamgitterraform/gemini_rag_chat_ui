import streamlit as st
import requests

st.set_page_config(page_title="RAG Chat UI", layout="wide")
st.title("💬 RAG Chat UI")
st.markdown("Ask any question based on your documents!")

backend_url = st.secrets.get("BACKEND_URL", "http://backend:8000/query")

if "messages" not in st.session_state:
    st.session_state["messages"] = []

for msg in st.session_state["messages"]:
    with st.chat_message(msg["role"]):
        st.markdown(msg["content"])

user_prompt = st.chat_input("Type your question here...")

if user_prompt:
    st.session_state["messages"].append({"role": "user", "content": user_prompt})
    with st.chat_message("user"):
        st.markdown(user_prompt)
    try:
        response = requests.post(backend_url, json={"query": user_prompt}, timeout=30)
        response.raise_for_status()
        answer = response.json().get("answer", "No answer found.")
    except Exception as e:
        answer = f"❌ Error fetching response: {str(e)}"
    with st.chat_message("assistant"):
        st.markdown(answer)
    st.session_state["messages"].append({"role": "assistant", "content": answer})