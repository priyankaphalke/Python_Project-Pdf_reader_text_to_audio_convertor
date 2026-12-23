import asyncio
import edge_tts
from pypdf import PdfReader
import gradio as gr

# 1. Define the function to convert PDF to Audio
async def pdf_to_audio(pdf_file, voice="en-IN-NeerjaNeural"):
    # Read the uploaded PDF file
    reader = PdfReader(pdf_file)
    
    # Loop through every page and collect the text
    text = ""
    for page in reader.pages:
        extracted = page.extract_text()
        if extracted:
            text += extracted + "\n"
            
    # Set the output file name
    output_path = "output.mp3"
    
    # Convert the collected text into speech and save it
    communicate = edge_tts.Communicate(text, voice=voice)
    await communicate.save(output_path)
    
    return output_path

# 2. Build the Gradio Web Interface
demo = gr.Interface(
    fn=pdf_to_audio,
    inputs=[
        gr.File(label="Upload your PDF", file_types=[".pdf"]),
        gr.Dropdown(
            choices=["en-IN-NeerjaNeural", "en-IN-PrabhatNeural", "en-US-AriaNeural", "en-US-GuyNeural"],
            value="en-IN-NeerjaNeural",
            label="Choose Voice"
        )
    ],
    outputs=gr.Audio(label="Generated Audio"),
    title="PDF to Audio Converter"
)

# 3. Launch the app
demo.launch()
