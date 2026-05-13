# import streamlit as st
# from chatbot import ask_chatbot
# import json
# import os

# # chat history file
# CHAT_HISTORY_FILE = "chat_history.json"

# def load_messages():
#     if os.path.exists(CHAT_HISTORY_FILE):
#         with open(CHAT_HISTORY_FILE, "r", encoding="utf-8") as file:
#             return json.load(file)
#     return []


# def save_messages(messages):
#     with open(CHAT_HISTORY_FILE, "w", encoding="utf-8") as file:
#         json.dump(messages, file, indent=4, ensure_ascii=False)

# # Page setup
# st.set_page_config(
#     page_title="LLaMA Chatbot",
#     page_icon="🤖"
# )

# st.title("🧠 LLaMA Chatbot")
# st.write("Chatbot with LangChain + Hugging Face LLaMA + Memory")

# # Load previous messages
# if "messages" not in st.session_state:
#     st.session_state.messages = load_messages()

# if st.sidebar.button("Clear Chat"):
#     st.session_state.messages = []
#     save_messages([])
#     st.rerun()


# # ----------------------------
# # Display previous messages
# # ----------------------------
# for msg in st.session_state.messages:
#     with st.chat_message(msg["role"]):
#         st.write(msg["content"])


# # ----------------------------
# # User input
# # ----------------------------
# user_input = st.chat_input("Type your message...")

# if user_input:
#     # Save user message
#     st.session_state.messages.append({
#         "role": "user",
#         "content": user_input
#     })

#     # Save to file
#     save_messages(st.session_state.messages)

#     with st.chat_message("user"):
#         st.write(user_input)

#     # Get bot response from backend
#     with st.chat_message("assistant"):
#         with st.spinner("Thinking..."):
#             response = ask_chatbot(user_input)
#             st.write(response)

#     # Save bot response in UI history
#     st.session_state.messages.append({
#         "role": "assistant",
#         "content": response
#     })

#     # Save to file
#     save_messages(st.session_state.messages)





import streamlit as st
from chatbot import ask_chatbot, get_chat_history, clear_chat_history

# ----------------------------
# Page setup
# ----------------------------
st.set_page_config(
    page_title="LLaMA Chatbot",
    page_icon=""
)

st.title("🧠 LLaMA Chatbot")
st.write("Chatbot with LangChain + Hugging Face LLaMA + Memory")

# ----------------------------
# Clear chat button
# ----------------------------
if st.sidebar.button("Clear Chat"):
    clear_chat_history()
    st.rerun()

# ----------------------------
# Display previous messages
# ----------------------------
messages = get_chat_history()

for msg in messages:
    with st.chat_message(msg["role"]):
        st.write(msg["content"])

# ----------------------------
# User input
# ----------------------------
user_input = st.chat_input("Type your message...")

if user_input:
    # Display user message immediately
    with st.chat_message("user"):
        st.write(user_input)

    # Get and display assistant response
    with st.chat_message("assistant"):
        with st.spinner("Thinking..."):
            response = ask_chatbot(user_input)
            st.write(response)

    st.rerun()