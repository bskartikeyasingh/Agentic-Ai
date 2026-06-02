#gradio with groq application
import gradio as gr
from groq import Groq
Api_key=""
Client=Groq(api_key=Api_key)
def chatbot(message,history):
    messages=[]
    for msg in history:
        messages.append(
            {
                "role":msg["role"],
                "content":msg["content"]
            }
        )
    messages.append(
        {
            "role":"user",
            "content": message
        }
    )
    response=Client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=messages
    )
    ai_rply=response.choices[0].message.content
    history.append({'role':'user',"content":message})
    history.append({'role':'assistant',"content":ai_rply})
    return ai_rply
Demo=gr.ChatInterface(
    fn=chatbot,
    title="groq with llama3 using groq api",
    description="chat with llama 3 using groq ai"
)
Demo.launch(share=True)

    