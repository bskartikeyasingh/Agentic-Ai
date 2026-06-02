from groq import Groq
api_key=""
Client=Groq(api_key=api_key)
while True:
    prompt=input("enter the prompt: ")
    if prompt.lower()=="exit":
        print("exiting the app")
        break
    response=Client