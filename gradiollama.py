import ollama
import gradio as gr

def chatbot(message, history):
    messages = []

    for msg in history:
        messages.append({
            "role": msg["role"],
            "content": msg["content"]
        })

    messages.append({
        "role": "user",
        "content": message
    })

    response = ollama.chat(
        model="llama3",
        messages=messages
    )

    ai_reply = response["message"]["content"]

    return ai_reply

demo = gr.ChatInterface(
    fn=chatbot,
    title="Ollama with Llama3",
    description="Chat with Llama3 using Ollama locally"
)

demo.launch(share=True)