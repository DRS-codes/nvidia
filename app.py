import streamlit as st
import requests

API_KEY = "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"

url = "https://integrate.api.nvidia.com/v1/chat/completions"

headers = {
    "Authorization": f"Bearer {API_KEY}",
    "Content-Type": "application/json"
}

st.title("Falcon AI Chatbot")

if "messages" not in st.session_state:
    st.session_state.messages = []

for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        st.write(msg["content"])

user_input = st.chat_input("Ask something...")

if user_input:
    
    st.session_state.messages.append({
        "role": "user",
        "content": user_input
    })

    with st.chat_message("user"):
        st.write(user_input)

    data = {
        "model": "tiiuae/falcon3-7b-instruct",
        "messages": st.session_state.messages,
        "temperature": 0.7,
        "max_tokens": 600
    }

    response = requests.post(url, headers=headers, json=data)
    print(response)

    reply = response.json()["choices"][0]["message"]["content"]

    st.session_state.messages.append({
        "role": "assistant",
        "content": reply
    })

    with st.chat_message("assistant"):
        st.write(reply)