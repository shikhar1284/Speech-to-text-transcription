import streamlit as st
import os
import time
from streamlit_option_menu import option_menu
from audio_recorder_streamlit import audio_recorder

from src.preprocessing import AudioPreprocessor
from src.speech_engine import SpeechEngine
from src.utils import TextUtils, Exporter

# --- Config ---
st.set_page_config(page_title="Dashboard - Speech-to-Text", page_icon="📊", layout="wide")

# --- Initialize Modules ---
@st.cache_resource
def get_preprocessor():
    return AudioPreprocessor(target_sr=16000)

@st.cache_resource
def get_speech_engine(model_type, whisper_size="base"):
    return SpeechEngine(model_type=model_type, whisper_model_size=whisper_size)

preprocessor = get_preprocessor()

# --- Helpers ---
def save_uploaded_file(uploaded_file):
    try:
        temp_dir = "data"
        os.makedirs(temp_dir, exist_ok=True)
        file_path = os.path.join(temp_dir, uploaded_file.name)
        with open(file_path, "wb") as f:
            f.write(uploaded_file.getbuffer())
        return file_path
    except Exception as e:
        st.error(f"Error saving file: {e}")
        return None

def display_stats(text, processing_time, duration):
    st.subheader("📊 Statistics")
    col1, col2, col3, col4 = st.columns(4)
    with col1:
        st.metric("Words", TextUtils.get_word_count(text))
    with col2:
        st.metric("Characters", TextUtils.get_char_count(text))
    with col3:
        st.metric("Audio Duration", f"{duration:.2f} s")
    with col4:
        st.metric("Processing Time", f"{processing_time:.2f} s")
        
    detected_lang = TextUtils.detect_language(text)
    st.info(f"**Detected Language:** {detected_lang}")

def display_downloads(text):
    st.subheader("📥 Download Transcript")
    col1, col2, col3 = st.columns(3)
    
    with col1:
        txt_bytes = Exporter.export_to_txt(text)
        st.download_button(label="Download TXT", data=txt_bytes, file_name="transcript.txt", mime="text/plain")
        
    with col2:
        try:
            pdf_bytes = Exporter.export_to_pdf(text)
            st.download_button(label="Download PDF", data=pdf_bytes, file_name="transcript.pdf", mime="application/pdf")
        except Exception as e:
            st.error(f"PDF generation failed: {e}")
            
    with col3:
        try:
            docx_bytes = Exporter.export_to_docx(text)
            st.download_button(label="Download DOCX", data=docx_bytes, file_name="transcript.docx", mime="application/vnd.openxmlformats-officedocument.wordprocessingml.document")
        except Exception as e:
            st.error(f"DOCX generation failed: {e}")

# --- UI Layout ---
st.title("🎛️ Transcription Dashboard")

# Sidebar settings
with st.sidebar:
    st.header("Settings")
    engine_choice = st.selectbox(
        "Select Speech Engine",
        ("speech_recognition", "whisper")
    )
    
    whisper_size = "base"
    if engine_choice == "whisper":
        whisper_size = st.selectbox(
            "Whisper Model Size",
            ("tiny", "base", "small")
        )
        st.warning("First run with Whisper will download the model weights.")

# Main content Tabs
tab1, tab2 = st.tabs(["📁 Upload Audio", "🎤 Record Audio"])

audio_bytes_to_process = None
audio_file_name = "recorded_audio.wav"
temp_file_path = None

with tab1:
    st.header("Upload an Audio File")
    uploaded_file = st.file_uploader("Choose a file", type=['wav', 'mp3', 'flac', 'ogg', 'm4a'])
    if uploaded_file is not None:
        st.audio(uploaded_file, format=f'audio/{uploaded_file.name.split(".")[-1]}')
        if st.button("Process Uploaded Audio", key="btn_upload"):
            with st.spinner("Saving and preprocessing audio..."):
                audio_bytes_to_process = uploaded_file.getvalue()
                audio_file_name = uploaded_file.name

with tab2:
    st.header("Record Audio via Browser")
    st.write("Click the mic icon to start/stop recording.")
    audio_bytes = audio_recorder()
    if audio_bytes:
        st.audio(audio_bytes, format="audio/wav")
        if st.button("Process Recorded Audio", key="btn_record"):
            audio_bytes_to_process = audio_bytes
            audio_file_name = "browser_recording.wav"

# --- Processing Pipeline ---
if audio_bytes_to_process:
    st.divider()
    st.header("Transcription Results")
    
    try:
        # Preprocessing Step
        with st.spinner("Preprocessing audio (normalizing, silence removal)..."):
            y, sr = preprocessor.preprocess(audio_bytes_to_process)
            duration = len(y) / sr
            
            # Save preprocessed to a temporary path for the engine
            temp_file_path = os.path.join("outputs", "temp_processed.wav")
            preprocessor.save_audio(y, sr, temp_file_path)
            
            # Visualizations
            st.subheader("Visualizations")
            col_v1, col_v2 = st.columns(2)
            with col_v1:
                fig_wave = preprocessor.plot_waveform(y, sr)
                st.pyplot(fig_wave)
            with col_v2:
                fig_spec = preprocessor.plot_spectrogram(y, sr)
                st.pyplot(fig_spec)

        # Transcription Step
        with st.spinner(f"Transcribing using {engine_choice}..."):
            engine = get_speech_engine(engine_choice, whisper_size)
            text, proc_time = engine.transcribe(temp_file_path)
            
            if not text:
                st.error("No speech detected or transcription failed.")
            else:
                st.subheader("📝 Transcript")
                st.text_area("Result", text, height=200)
                
                # Copy to clipboard (Simulated via markdown as Streamlit lacks native clipboard without custom components)
                st.markdown(f"```text\n{text}\n```")
                
                # Stats and Downloads
                display_stats(text, proc_time, duration)
                display_downloads(text)
                
    except Exception as e:
        st.error(f"An error occurred during processing: {e}")
        st.exception(e)
    finally:
        # Cleanup temp file
        if temp_file_path and os.path.exists(temp_file_path):
            try:
                os.remove(temp_file_path)
            except:
                pass
