#pip install gradio
import gradio as g
with g.Blocks() as demo:
    g.Markdown("##hello gradio!!")
    input_text=g.Textbox(label="enter your name")
    output_text=g.Textbox(label="output")
    btn=g.Button("Submit")
    btn.click(
        fn=lambda x:x.upper(),
        inputs=input_text,
        outputs=output_text
    )
demo.launch(share=True)