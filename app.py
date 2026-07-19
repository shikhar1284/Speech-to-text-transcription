import streamlit as st
import os

# Create necessary directories if they don't exist
os.makedirs("data", exist_ok=True)
os.makedirs("models", exist_ok=True)
os.makedirs("outputs", exist_ok=True)

st.set_page_config(
    page_title="Speech-to-Text System",
    page_icon="🎙️",
    layout="wide",
    initial_sidebar_state="expanded"
)

st.title("🎙️ Speech-to-Text Transcription System")

st.markdown("""
Welcome to the AI-powered Speech-to-Text application!

This tool allows you to convert spoken audio into accurate text using state-of-the-art machine learning models.

### 🚀 Key Features
- **Upload Audio**: Support for WAV, MP3, FLAC, OGG, and M4A formats.
- **Record Audio**: Record directly from your browser.
- **Multiple Engines**: Choose between Google's `SpeechRecognition` API and OpenAI's local `Whisper` model.
- **Visualizations**: View interactive audio waveforms and spectrograms.
- **Export**: Download your transcripts in TXT, PDF, or DOCX formats.
- **Insights**: Get real-time statistics including word count, character count, and processing time.

---

👈 **Please select a page from the sidebar to begin.**
""")

st.info("Tip: Use the **Home** page to access the transcription dashboard.")
