import langchain
print(langchain.__version__)



import os
from dotenv import load_dotenv

load_dotenv()

# Load API keys securely
# os.environ["HUGGINGFACEHUB_API_TOKEN"] = os.getenv("HUGGINGFACEHUB_API_TOKEN")
# os.environ["GEMINI_API_KEY"] = os.getenv("GEMINI_API_KEY")

# from langchain.chat_models import init_chat_model

# # #Hugging Face Model (FIXED)
# # model = init_chat_model(
# #     "huggingface:microsoft/Phi-3-mini-4k-instruct",
# #     temperature=0.7,
# #     max_new_tokens=200,   
# # )

# # response = model.invoke("write a essay on the importance of AI in education")
# # print(response.content)

# # # Gemini Model
# model = init_chat_model(
#     "google_genai:gemini-2.5-flash-lite"
# )

# # response = gemini_model.invoke("Tell me a joke about programming.")
# # print(response.content)

# from langchain.tools import tool

# @tool
# def get_weather(city: str) -> str:
#     """Get weather info"""
#     return f"The weather in {city} is sunny"

# model_with_tool = model.bind_tools([get_weather])
# response= model_with_tool.invoke("what is the current weather in New York?")
# print(response)



# if response.tool_calls:
#     for tool_call in response.tool_calls:
#         if tool_call["name"] == "get_weather":
#             result = get_weather.invoke(tool_call["args"])
#             print(result)


##streaming response
# response = gemini_model.invoke("Tell me a joke about programming.")    
# for chunk in response.stream():
#     print(chunk.content)

# chatbot with langchain with history 
#



from langchain.chat_models import init_chat_model
from langchain_core.chat_history import InMemoryChatMessageHistory
from langchain_core.runnables.history import RunnableWithMessageHistory

load_dotenv()

# Load model 
model = init_chat_model("google_genai:gemini-2.5-flash-lite")

# Store histories 
store = {}

# Function to get session history
def get_session_history(session_id: str):
    if session_id not in store:
        store[session_id] = InMemoryChatMessageHistory()
    return store[session_id]

# Wrap model with history
chatbot = RunnableWithMessageHistory(
    model,
    get_session_history,
)

print(" Chatbot started (type 'exit' to stop)\n")

session_id = "user_1"  # you can change per user

while True:
    user_input = input("You: ")

    if user_input.lower() == "exit":
        print("Goodbye ")
        break

    response = chatbot.invoke(
        user_input,
        config={"configurable": {"session_id": session_id}},
    )

    print("Bot:", response.content)

# Langgraph model
# from langchain.chat_models import init_chat_model
# from langgraph.graph import StateGraph, END
# model = init_chat_model("google_genai:gemini-2.5-flash-lite")

# class State(dict):
#     pass

# def chatbot(state):
#     user_input = state.get("input")

#     if not user_input or not isinstance(user_input, str):
#         return {"output": "Please enter a valid question."}

#     user_input = user_input.strip()

#     if user_input == "":
#         return {"output": "Input cannot be empty."}

#     try:
#         print("DEBUG:", user_input)
#         response = model.invoke(user_input)
#         return {"output": response.content}
#     except Exception as e:
#         return {"output": f"Error: {str(e)}"}

# graph = StateGraph(State)
# graph.add_node("chatbot", chatbot)
# graph.set_entry_point("chatbot")
# graph.add_edge("chatbot", END)

# app = graph.compile()

# while True:
#     user_input = input("You: ")

#     if user_input.lower() == "exit":
#         break

#     result = app.invoke({"input": user_input})
#     print("Bot:", result["output"])






