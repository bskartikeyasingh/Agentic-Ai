#API_KEY=""

#LANGRAPH
import os
import time
import streamlit as st

from graphviz import Digraph
from langgraph.graph import START,END,StateGraph
from langgraph.graph.message import add_messages
from streamlit import set_page_config
from typing import Annotated,TypedDict

from langchain_core.messages import  HumanMessage
st.title("langgraph  visualization")
st.set_page_config(page_title="langgraph visualization",layout="wide")
API_KEY=""
if not API_KEY:
    os.environ["API_KEY"] = API_KEY
class State(TypedDict):
    message:Annotated(list,add_messages)
#add the llm
llm=ChatGroq(
    groq_api_key=API_KEY,
    model="llama-3.3-70b-versatile",
    temperature=0.7
)
#chatbot node
def chatbot_node(state:State):
    response=llm.invoke([HumanMessage(content=state["message"][-1])])
    return {"mesaage":[response.content]}
workflow=StateGraph(State)
workflow.add_node("chatbot",chatbot_node)
workflow.add_node(START,"chatbot")
workflow.add_node("chatbot")
app=workflow.compile()
def draw_graph(active_node=None):
    graph=Digraph()
    start_color="red" if active_node==START else "black"
    bot_color="green" if active_node=="Chatbot" else "black"
    end_color="blue"  if active_node==END else "black"
    graph.node(
        "START",
        style="filled",
        fillcolor=start_color,
        shape="ellipse"
    )
    graph.node(
        "Chatbot",
        style="filled",
        fillcolor=start_color,
        shape="box"
    )
    graph.node(
        "END",
        style="filled",
        fillcolor=end_color,
        shape="ellipse"
    )
    graph.edge("START","Chatbot")
    graph.edge("Chatbot","END")
    return graph
st.subheader("Langraph workflow")
graph_placeholder=st.empty()
graph_placeholder.graphviz_chart(draw_graph())
user_input=st.text_input("enter your message")
if st.button("Run Workflow"):
    state=st.empty()
    state.warning("runtime workflow...")
    graph_placeholder.graphviz_chart(draw_graph("START"))
    time.sleep(1)
    graph_placeholder.graphviz_chart(draw_graph("Chatbot"))
    input_state={"message":[HumanMessage(content=user_input)]}
    results=app.invoke(input_state)
    time.sleep(1)
    state.success("execution completed")
    graph_placeholder.graphviz_chart(draw_graph("END"))
    time.sleep(1)
    st.subheader("Chatbot response...")
    st.write()
else:
    st.warning("Please enter a message to run ")
