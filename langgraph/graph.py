# Langsmith: 3-Agent Chatbot with LangSmith Integration
#langsmith config
import os
os.environ["LANGCHAIN_API_KEY"]=""
os.environ["LANGCHAIN_TRACING_V2"]="true"
os.environ["LANGCHAIN_PROJECT"]="3-Agent Chatbot"

# Groq Key
os.environ["GROQ_API_KEY"]=""

from langgraph.graph import StateGraph
from langchain_groq import ChatGroq

# llm(groq)
llm = ChatGroq(
    model="llama-3.1-8b-instant",
    temperature=0.5
)
from langsmith import traceable


#agents 

# Agent 1 understand users query 
@traceable (name="Agent1-understand")
def agent1(state):
    user_input = state["input"]
    response = llm.invoke(f"understand the user query:{user_input}")
    return{"step1":response.content}

# Agent 2: process/improve

@traceable (name="Agent2-process")
def agent2(state):
    response =llm.invoke(f"improve and expand this:{state['step1']}")
    return{"step2":response.content}

# Agent 3: final answer
@traceable (name="Agent3-final")
def agent3(state):
    response= llm.invoke(f"Give final clear answer:{state['step2']}")
    return{"final":response.content}


# Graph 
graph=StateGraph(dict)

graph.add_node("agent1",agent1)
graph.add_node("agent2",agent2)
graph.add_node("agent3",agent3)

#Flow

graph.add_edge("agent1","agent2")
graph.add_edge("agent2","agent3") 

# Entry point 
graph.set_entry_point("agent1")

#compile graph
app=graph.compile()

print("3-Agent Chatbot Started(type 'exit' to stop)")
  
while True:
    user_input = input("you:")
    if user_input.lower()== "exit":
       print("Goodbye")
       break

    try:
        response=app.invoke({"input":user_input})
        print("Bot:",response['final'])

    except Exception as e:
       print("Error:",str(e))




