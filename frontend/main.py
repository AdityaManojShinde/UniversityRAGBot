import streamlit as st

# pages

chat_page = st.Page("chat_ui.py", title="Chatbot",icon="🤖")
settings_page = st.Page("settings.py", title="Settings", icon="⚙️")

nav = st.navigation([chat_page,settings_page])

nav.run()