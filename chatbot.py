from dotenv import load_dotenv

from langchain_huggingface import ChatHuggingFace, HuggingFaceEndpoint
from langchain_core.chat_history import InMemoryChatMessageHistory
from langchain_core.runnables.history import RunnableWithMessageHistory
from langchain_core.prompts import ChatPromptTemplate, MessagesPlaceholder
from langchain_core.output_parsers import StrOutputParser
import os  
import json 
load_dotenv()


#json history function 
CHAT_HISTORY_FILE = "chat_history.json"

def load_messages():
    if os.path.exists(CHAT_HISTORY_FILE):
        with open(CHAT_HISTORY_FILE, "r", encoding="utf-8") as file:
            return json.load(file)
    return []

def save_messages(messages):
    with open(CHAT_HISTORY_FILE, "w" , encoding= "utf-8") as file:
        json.dump(messages, file, indent=4, ensure_ascii= False)

def get_chat_history():
    return load_messages()

def clear_chat_history():
    save_messages([])

    global store
    store = {}   

# Load Hugging Face LLaMA model
llm = HuggingFaceEndpoint(
    repo_id="meta-llama/Llama-3.2-1B-Instruct",
    task="conversational",
    temperature=0.7,
    max_new_tokens=250,
)

model = ChatHuggingFace(llm=llm)

# Chain prompt with history
prompt = ChatPromptTemplate.from_messages([
    ("system", "You are a helpful chatbot. Use previous chat history to answer naturally."),
    MessagesPlaceholder(variable_name="history"),
    ("human", "{input}")
])

# Chain method
chain = prompt | model | StrOutputParser()

# Store histories
store = {}


def get_session_history(session_id: str):
    if session_id not in store:
        history = InMemoryChatMessageHistory()

        # Load old JSON messages into LangChain memory
        old_messages = load_messages()

        for msg in old_messages:
            if msg["role"] == "user":
                history.add_user_message(msg["content"])
            elif msg["role"] == "assistant":
                history.add_ai_message(msg["content"])

        store[session_id] = history

    return store[session_id]


chatbot = RunnableWithMessageHistory(
    chain,
    get_session_history,
    input_messages_key="input",
    history_messages_key="history",
)

session_id = "user_1"


# ----------------------------
# Main backend function
# ----------------------------
def ask_chatbot(user_input: str):
    # Load old UI messages
    messages = load_messages()

    # Save user message
    messages.append({
        "role": "user",
        "content": user_input
    })
    save_messages(messages)

    # Get chatbot response
    response = chatbot.invoke(
        {"input": user_input},
        config={"configurable": {"session_id": session_id}},
    )

    # Save assistant response
    messages.append({
        "role": "assistant",
        "content": response
    })
    save_messages(messages)

    return response


































# # Function to get session history
# def get_session_history(session_id: str):
#     if session_id not in store:
#         store[session_id] = InMemoryChatMessageHistory()
#     return store[session_id]

# # Wrap chain with history
# chatbot = RunnableWithMessageHistory(
#     chain,
#     get_session_history,
#     input_messages_key="input",
#     history_messages_key="history",
# )

# print("Chatbot started (type 'exit' to stop)\n")

# session_id = "user_1"

# def ask_chatbot(user_input: str):
#     response = chatbot.invoke(
#         {"input": user_input},
#         config={"configurable": {"session_id": session_id}},
#     )
#     return response
    