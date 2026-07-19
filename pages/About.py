import streamlit as st

st.set_page_config(page_title="About - Speech-to-Text", page_icon="ℹ️")

st.title("ℹ️ About the Project")

st.markdown("""
## 🎙️ Speech-to-Text Transcription System

This project is a beginner-friendly, industry-standard AI application built with Python. 

### 🛠️ Tech Stack
- **Language**: Python 3.11+
- **Frontend**: Streamlit, Streamlit Option Menu
- **Audio Processing**: Librosa, PyDub, Soundfile, FFmpeg
- **Speech Engines**: SpeechRecognition (Google), OpenAI Whisper
- **Data Manipulation**: NumPy, Pandas
- **Visualizations**: Matplotlib
- **Text Utilities**: NLTK, FPDF, python-docx, langdetect

### 📦 Deployment Guide

You can deploy this application using several platforms:

#### 1. Streamlit Community Cloud (Recommended)
1. Push your code to a GitHub repository.
2. Go to [share.streamlit.io](https://share.streamlit.io).
3. Click "New app" and select your repository, branch, and `app.py` as the main file.
4. **Note:** Since `ffmpeg` is required by `pydub`/`librosa`, you must add a `packages.txt` file in your root directory containing the word `ffmpeg` so Streamlit Cloud installs the system dependency.

#### 2. Render
1. Create a `Dockerfile` for your project.
2. Ensure the Dockerfile installs `ffmpeg` (e.g., `RUN apt-get update && apt-get install -y ffmpeg`).
3. Deploy as a Web Service on Render linking to your GitHub repository.

#### 3. Hugging Face Spaces
1. Create a new Space on Hugging Face and select Streamlit as the SDK.
2. Upload your files.
3. Similar to Streamlit Cloud, you may need a `packages.txt` for `ffmpeg`.

### 👨‍💻 Author
Built as a comprehensive Machine Learning portfolio project.
""")
