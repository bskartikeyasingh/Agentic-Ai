#streamlit----developes website applications
#pip install streamlit
import streamlit as st
st.title("AI agent with groq ")
st.header("Welcome to AI agent Groq")
st.subheader("capabilities")
st.write("This is the streamlir app that demonstrates use of ai agents")
st.text(" to get started enter the prompt simply ")
st.markdown("### Example prompts ###")
st.markdown("-**general quesry:** what isthe capital of india?")
st.header("try it out")
user_input=st.text_input("enter the name here")
st.write(f"hello {user_input} welcome to AI agent")
number_input=st.number_input("enter the number to see its square",min_value=0)
if number_input:
    st.write(f"the square of {number_input} is {number_input**2}")
user_pass=st.text_input("enetr the password",type="password")
if user_pass:
    st.write("password is secured")
gender=st.radio("select your gender",['male','female'])
st.write(gender)
check_box=st.checkbox("accept the terms  & conditions")
if check_box:
    st.write("thankyoy!!!!!!")
if st.button("submit"):
    st.write("generating response......")