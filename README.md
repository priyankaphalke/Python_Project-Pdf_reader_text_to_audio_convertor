# PDF to Audio Converter

A Python-based web application that extracts text from PDF documents and converts it into speech. Upload a PDF, choose a voice, and listen to the generated audio.

## Features

- Upload PDF files through a Gradio interface.
- Extract text from PDF pages using pypdf.
- Convert extracted text into speech using edge-tts.
- Choose between four voices:
  - en-IN-NeerjaNeural – Indian English (Female)
  - en-IN-PrabhatNeural – Indian English (Male)
  - en-US-AriaNeural – US English (Female)
  - en-US-GuyNeural – US English (Male)
- Play generated audio directly in the application.

## Tech Stack

- Python
- Gradio
- pypdf
- edge-tts

## Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/priyankaphalke/Python_Project-Pdf_reader_text_to_audio_convertor.git
cd Python_Project-Pdf_reader_text_to_audio_convertor
```

### 2. Create a virtual environment

```bash
python -m venv .venv
```

Activate it on Windows:

```powershell
.venv\Scripts\Activate.ps1
```

### 3. Install dependencies

```bash
pip install gradio pypdf edge-tts
```

### 4. Run the application

```bash
python app.py
```

Open the local Gradio URL displayed in the terminal.

## How It Works

1. Upload a PDF document.
2. Select your preferred voice.
3. The application extracts text from the PDF.
4. Edge TTS converts the extracted text into speech.
5. Listen to the generated audio.

## Project Structure

```text
PDF-Reader-Text-to-Audio/
├── app.py
├── priyanka.pdf
├── .gitignore
└── README.md
```

## Limitations

- Requires an internet connection for text-to-speech conversion.
- Scanned PDFs containing only images may not work because OCR is not implemented.

## License

No license has been specified yet.
