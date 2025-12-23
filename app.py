import streamlit as st
import PyPDF2
import pyttsx3
import speech_recognition as sr
from sentence_transformers import SentenceTransformer
import faiss
import numpy as np
import tempfile
import torch

# ------------------ Setup ------------------
st.title("📚 Interactive Study Tool (Local LLM)")
st.write("PDF Q&A + Audio Dialogue + Video Summaries")

# Initialize TTS engine
tts_engine = pyttsx3.init()

# Force CPU for embeddings to avoid GPU issues
device = torch.device("cpu")
embed_model = SentenceTransformer('all-MiniLM-L6-v2', device=str(device))

# ------------------ PDF Upload ------------------
pdf_file = st.file_uploader("Upload Economics Chapter PDF", type=["pdf"])
pdf_text = ""
chunks = []
embeddings = None
faiss_index = None

if pdf_file:
    reader = PyPDF2.PdfReader(pdf_file)
    for page in reader.pages:
        text = page.extract_text()
        if text:
            pdf_text += text + "\n"
    if pdf_text.strip() == "":
        st.error("PDF contains no readable text!")
    else:
        st.success("PDF loaded successfully!")

        # Split text into chunks
        chunk_size = 500
        for i in range(0, len(pdf_text), chunk_size):
            chunks.append(pdf_text[i:i+chunk_size])

        if chunks:
            # Compute embeddings
            chunk_embeddings = embed_model.encode(chunks)
            embeddings = np.array(chunk_embeddings).astype("float32")

            # Create FAISS index
            faiss_index = faiss.IndexFlatL2(embeddings.shape[1])
            faiss_index.add(embeddings)
            st.success("PDF embeddings created!")
        else:
            st.error("No text chunks found in PDF.")

# ------------------ Video Summaries ------------------
st.subheader("Video Summaries")
video_urls = [
    "https://youtu.be/Ec19ljjvlCI",
    "https://www.youtube.com/watch?v=Z_S0VA4jKes&t=3s"
]
for url in video_urls:
    st.video(url)

# ------------------ Audio Input ------------------
st.subheader("🎤 Ask Questions via Audio")
audio_file = st.file_uploader("Upload your question (wav/mp3)", type=["wav","mp3"])
question = None
if audio_file:
    recognizer = sr.Recognizer()
    with sr.AudioFile(audio_file) as source:
        audio_data = recognizer.record(source)
        try:
            question = recognizer.recognize_google(audio_data)
            st.write(f"**You asked:** {question}")
        except:
            st.error("Could not recognize audio")

# ------------------ Text Input ------------------
st.subheader("💬 Ask Questions via Text")
question_text = st.text_input("Type your question here")
if question_text:
    question = question_text

# ------------------ Local PDF Q&A ------------------
if st.button("Get Answer"):
    if not pdf_file or faiss_index is None:
        st.error("Upload a PDF first!")
    elif not question:
        st.error("Ask a question via text or audio!")
    else:
        # Embed question
        q_emb = embed_model.encode([question]).astype("float32")
        # Retrieve top 3 chunks
        D, I = faiss_index.search(q_emb, min(3, len(chunks)))  # avoid IndexError
        answer_chunks = [chunks[i] for i in I[0] if i < len(chunks)]
        answer = "\n".join(answer_chunks) if answer_chunks else "No relevant content found."

        st.write("**Answer from PDF (retrieval):**")
        st.info(answer)

        # Convert answer to speech and play in Streamlit
        with tempfile.NamedTemporaryFile(delete=False, suffix=".mp3") as tmpfile:
            tts_engine.save_to_file(answer, tmpfile.name)
            tts_engine.runAndWait()
            st.audio(tmpfile.name, format="audio/mp3")
