import streamlit as st
from groq import Groq
st.set_page_config(
    page_title="groq ai chat bot",
    page_icon="🤖",
    layout="centered"
)

st.title("groq ai chat bot application")
st.write("Chat with llama3 using groq API")
api_key = ""
# Initialize session state
if "messages" not in st.session_state:
    st.session_state.messages = []
# Display previous messages
for mesg in st.session_state.messages:
    with st.chat_message(mesg["role"]):
        st.write(mesg["content"])
# User input
user_input = st.chat_input("Type your message here ...")
if user_input and api_key:
    with st.chat_message("user"):
        st.markdown(user_input)
    st.session_state.messages.append({
        'role': 'user',
        'content': user_input
    })
    Client = Groq(api_key=api_key)
    response = Client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=st.session_state.messages
    )
    ai_reply = response.choices[0].message.content
    with st.chat_message("assistant"):
        st.markdown(ai_reply)
    st.session_state.messages.append({
        'role': 'assistant',
        'content': ai_reply
    })
if not api_key:
    st.warning("please enter your api key...")