# 📚 Interactive Study Tool (Local LLM)

## Project Overview
The **Interactive Study Tool** is a local AI-powered study assistant built with Streamlit. It enables users to upload PDF chapters, ask questions via text or audio, retrieve relevant answers from the PDF using embeddings and FAISS, and view video summaries. Answers can also be converted to speech for an interactive learning experience.

---

## Features
- **PDF Q&A:** Upload any PDF and ask questions. The tool retrieves answers from the content.
- **Audio Questions:** Ask questions via voice input.
- **Text Questions:** Ask questions by typing.
- **Video Summaries:** Watch curated educational videos related to the topic.
- **Text-to-Speech:** Convert AI answers into audio for easy listening.
- **Local Embeddings:** Uses `SentenceTransformer` and FAISS for fast local retrieval without internet dependency.

---

## Technologies Used
- **Streamlit** – Web interface for interactive experience
- **PyPDF2** – PDF parsing
- **pyttsx3** – Text-to-speech conversion
- **SpeechRecognition** – Audio-to-text conversion
- **SentenceTransformers** – Embedding generation
- **FAISS** – Efficient similarity search for PDF content
- **NumPy** – Array and vector operations

---

## Installation

1. Clone the repository:
```bash
git clone <your-repo-link>
cd interactive_study_tool
Create a virtual environment:

python -m venv .venv


Activate the virtual environment:

Windows:

.venv\Scripts\activate


Linux/Mac:

source .venv/bin/activate


Install dependencies:

pip install -r requirements.txt

Usage

Run the Streamlit app:

python -m streamlit run app.py


Upload a PDF chapter.

Ask questions via text or audio.

Retrieve answers from the PDF.

Play video summaries for additional learning.

Requirements

Python 3.10+

All Python packages listed in requirements.txt

Notes

The tool works entirely locally for PDF question answering using embeddings and FAISS.

For large PDFs, embedding computation may take time.

Ensure audio files are clear for better speech recognition accuracy.

License

MIT License

Author

Kathhirvel M.
Knowledge Institute of Technology, Salem, Tamil Nadu

I can also **create a ready `requirements.txt`** file for this project so you can just install all dependencies with one command. Do you want me to do that?
