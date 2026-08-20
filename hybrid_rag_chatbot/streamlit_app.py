import streamlit as st

import requests

FASTAPI_URL = "http://127.0.0.1:8000/ask"

st.set_page_config(
    page_title="Hybrid RAG Chatbot",
    page_icon="🤖",
    layout="wide"
)

st.title("🤖 Hybrid RAG Search System")

st.write("Ask questions about the uploaded PDF document.")

st.title("Hello Mini")
st.write("If you can see this, Streamlit is working.")

if "messages" not in st.session_state:
    st.session_state.messages = []

for message in st.session_state.messages:

    with st.chat_message(
        message["role"]
    ):
        st.markdown(
            message["content"]
        )

question = st.chat_input(
    "Ask a question..."
)

if question:

    st.session_state.messages.append(
        {
            "role": "user",
            "content": question
        }
    )

    with st.chat_message("user"):
        st.markdown(question)

    with st.chat_message("assistant"):

        with st.spinner(
            "Searching documents..."
        ):

            try:
                response = requests.post(FASTAPI_URL, json={"question": question})
                if response.status_code == 200:
                    answer = response.json()["answer"]
                else:
                    answer = f"Error from server: {response.status_code}"
            except Exception:
                answer = "Could not connect to FastAPI backend. Is uvicorn running?"

            st.markdown(answer)

    st.session_state.messages.append(
        {
            "role": "assistant",
            "content": answer
        }
    )