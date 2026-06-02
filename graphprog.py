#graph viz
#diagraph
#pip install graphviz
import streamlit as st
from graphviz import Digraph
def create_graph():
    graph=Digraph()
    graph.node("S","Start")
    graph.node("UP","USER PROMPT")
    graph.node("AA","AI AGENT")
    graph.node("LLM","LLM MODEL")
    graph.node("LC","LANGCHAIN")
    graph.node("O","OUTPUT")
    graph.edge("S","UP",label='Edge S-UP ')
    graph.edge("UP","AA",label='Edge UP-AA ')      
    graph.edge("AA","LLM",label='Edge AA-LLM ')  
    graph.edge("LLM","LC",label='Edge LLM-LC ')  
    graph.edge("LC","O",label='Edge LC-0 ')    

    return graph
def main():
    st.title("Graph Visualizer with Graphviz")
    graph=create_graph()
    st.graphviz_chart(graph)

if __name__=="__main__":
    main()
