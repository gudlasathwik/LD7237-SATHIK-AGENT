import ollama
import streamlit as st

from agent import run_agent


st.set_page_config(
    page_title="My Local AI Agent",
    page_icon="🤖",
    layout="wide",
)

st.title("🤖 My Local Intelligent AI Agent")
st.caption(
    "Powered by Python, Ollama and Qwen3 | "
    "Runs locally without external API keys"
)

if "messages" not in st.session_state:
    st.session_state.messages = []

for message in st.session_state.messages:
    if isinstance(message, dict) and message["role"] in {"user", "assistant"}:
        with st.chat_message(message["role"]):
            st.markdown(message["content"])

user_input = st.chat_input("Ask your AI agent anything...")

if user_input:
    with st.chat_message("user"):
        st.markdown(user_input)

    with st.chat_message("assistant"):
        with st.spinner("AI agent is thinking..."):
            try:
                answer = run_agent(user_input, st.session_state.messages)
            except (
                ollama.RequestError,
                ollama.ResponseError,
                OSError,
                TypeError,
                ValueError,
            ) as error:
                st.error(f"Agent error: {error}")
            else:
                st.markdown(answer)

with st.sidebar:
    st.header("Agent Controls")
    st.write("Model: qwen3:4b")
    st.write("Runtime: Ollama")
    st.write("Mode: Local")

    if st.button("Clear Conversation"):
        st.session_state.messages = []
        st.rerun()

    st.divider()
    st.subheader("Available Tools")
    st.write("✓ Current date and time")
    st.write("✓ Save notes")
    st.write("✓ Read saved notes")
