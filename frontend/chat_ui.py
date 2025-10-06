import streamlit as st
import api_call as api_client  # Your updated api.py file
import uuid

st.set_page_config(page_title="MIT ADT Chatbot", page_icon="💬", layout="wide")

# --- Initialize Session State ---
if "session_id" not in st.session_state:
    st.session_state.session_id = str(uuid.uuid4())
    st.session_state.messages = [
        {"role": "assistant", "content": "Hello! How can I help you today?"}
    ]

# --- CHAT INTERFACE ---
st.header("MIT ADT Unversity Chat AI 🤖")

# Display all past messages
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# Accept user input
if prompt := st.chat_input("Ask a question..."):
    # Add user message to the chat history and display it
    st.session_state.messages.append({"role": "user", "content": prompt})
    with st.chat_message("user"):
        st.markdown(prompt)

    # Get the AI's response from the RAG agent API
    with st.chat_message("assistant"):
        with st.spinner("Thinking..."):
            # This now calls the RAG agent API chat function
            response = api_client.agent_chat(prompt)
            st.markdown(response)

    # Add the full AI response to the chat history for context
    st.session_state.messages.append({"role": "assistant", "content": response})

# --- SIDEBAR FOR CHAT CONTROLS ---
with st.sidebar:
    if st.button("Clear Chat", type="primary"):
        st.session_state.messages = [
            {"role": "assistant", "content": "Hello! How can I help you today?"}
        ]
        st.session_state.session_id = str(uuid.uuid4())
        st.toast("Chat history cleared", icon="🧹")
        st.rerun()