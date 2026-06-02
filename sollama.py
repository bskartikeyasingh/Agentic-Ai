import streamlit as st
import ollama
st.title("ollama ai chat bot application")
st.set_page_config(
    page_title="ollmaaaaaaa ai chat bot",
    page_icon="🤖",
    layout="centered"
)
# Initialize session state
if "messages" not in st.session_state:
    st.session_state.messages = []
for mesg in st.session_state.messages:
    with st.chat_message(mesg["role"]):
        st.write(mesg["content"])
prompt=st.chat_input("ask anything")
if prompt:
    with st.chat_message("user"):
        st.markdown(prompt)
    st.session_state.messages.append(
        {
            "role":"user",
            "content":prompt
        }
    )
    with st.chat_message("assistant"):
        message_placeholder=st.empty()
        full_response=" "
        stream=ollama.chat(
            model="llama3.2",
            messages=st.session_state.messages,
            stream=True

        )
        for chunk in stream:
            content=chunk["message"]["content"]
            full_response +=content
            message_placeholder.markdown(full_response+" ")
        message_placeholder.markdown(full_response)
    st.session_state.messages.append(
        {
            "role":"assistant",
            "content":full_response
        }
    )
