"""Web chat: streamlit run app.py"""
import os

import streamlit as st

st.set_page_config(page_title="Groq Chat", page_icon="💬")

# On Streamlit Cloud the key lives in "Secrets"; locally, from an environment variable
try:
    for name in ("GROQ_API_KEY",):
        if name in st.secrets:
            os.environ[name] = str(st.secrets[name])
except FileNotFoundError:
    pass

from groq import generate_response  # noqa: E402 (must come after secrets)

st.title("Groq Chat")

with st.sidebar:
    temperature = st.slider("Creativity (temperature)", 0.0, 1.5, 0.3, 0.1)
    max_tokens = st.slider("Maximum answer length (tokens)", 256, 4096, 1024, 256)
    if st.button("Clear chat"):
        st.session_state.messages = []

messages = st.session_state.setdefault("messages", [])
for msg in messages:
    st.chat_message(msg["role"]).markdown(msg["content"])

if prompt := st.chat_input("Ask anything"):
    st.chat_message("user").markdown(prompt)
    messages.append({"role": "user", "content": prompt})
    with st.spinner("Thinking..."):
        # Send only recent turns to stay within token limits
        answer = generate_response(messages[-10:], temperature, max_tokens)
    st.chat_message("assistant").markdown(answer)
    messages.append({"role": "assistant", "content": answer})
