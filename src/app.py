import streamlit as st
import sys
import os

# Add src folder to Python path
current_dir = os.path.dirname(os.path.abspath(__file__))
sys.path.append(current_dir)

from chatbot.model import Chatbot

bot = Chatbot()

st.set_page_config(page_title="Customer Support Chatbot")

st.title("🤖 Customer Support Chatbot")
st.write("Ask me about orders, refunds, pricing, or support.")

if "messages" not in st.session_state:
    st.session_state.messages = []

# Show chat history
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.write(message["content"])

# Chat input
user_input = st.chat_input("Type your message here...")

if user_input:
    st.session_state.messages.append({"role": "user", "content": user_input})

    with st.chat_message("user"):
        st.write(user_input)

    response = bot.reply(user_input)

    st.session_state.messages.append({"role": "assistant", "content": response})

    with st.chat_message("assistant"):
        st.write(response)