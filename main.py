import streamlit as st
from openai import OpenAI
from dotenv import load_dotenv
import os

# -----------------------------
# Load env
# -----------------------------
load_dotenv()
API_KEY = st.secrets['OPEN_ROUTER']

if not API_KEY:
    st.error("OPENROUTER_API_KEY not found in .env")
    st.stop()

# -----------------------------
# OpenRouter client (OpenAI SDK)
# -----------------------------
client = OpenAI(
    base_url="https://openrouter.ai/api/v1",
    api_key=API_KEY,
)

# -----------------------------
# Streamlit setup
# -----------------------------
st.set_page_config(page_title="AI Chatbot", page_icon="🤖")
st.title("🤖 AI Chatbot (OpenRouter)")

# -----------------------------
# Session state
# -----------------------------
if "messages" not in st.session_state:
    st.session_state.messages = []

# -----------------------------
# Sidebar
# -----------------------------
with st.sidebar:
    if st.button("🧹 Clear Chat"):
        st.session_state.messages = []
        st.rerun()

# -----------------------------
# Display chat
# -----------------------------
for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        st.markdown(msg["content"])

# -----------------------------
# Input
# -----------------------------
prompt = st.chat_input("Type your message...")

if prompt:
    # User message
    st.session_state.messages.append({
        "role": "user",
        "content": prompt
    })

    with st.chat_message("user"):
        st.markdown(prompt)

    # AI response
    with st.chat_message("assistant"):
        with st.spinner("Thinking..."):
            try:
                response = client.chat.completions.create(
                    model="nvidia/nemotron-3-nano-omni-30b-a3b-reasoning:free",  # free model
                    messages=st.session_state.messages,
                )
                reply = response.choices[0].message.content
            except Exception as e:
                reply = f"Error: {str(e)}"

            st.markdown(reply)

    # Save response
    st.session_state.messages.append({
        "role": "assistant",
        "content": reply
    })