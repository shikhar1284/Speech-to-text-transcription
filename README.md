# Speech-to-Text Transcription System

An end-to-end Machine Learning project that converts spoken audio into accurate text using Streamlit, SpeechRecognition, and OpenAI's Whisper model.

## Features
- Upload Audio files in various formats (WAV, MP3, FLAC, OGG, M4A).
- Record Audio directly from the browser.
- Perform Speech-to-Text transcription using two engines:
  - SpeechRecognition (Google API)
  - OpenAI Whisper Base Model
- Visualize audio with Waveforms and Spectrograms.
- Download Transcripts (TXT, PDF, DOCX).
- Statistics (Word count, Character count, Audio Duration, Processing Time).
- Bonus Features: Language Detection.

## Installation

### Prerequisites
- Python 3.11+
- FFmpeg installed and added to system PATH. (Required for pydub to process non-WAV formats).
  - **Windows**: Download from [gyan.dev](https://www.gyan.dev/ffmpeg/builds/) or install via `winget install ffmpeg`.

### Step-by-Step Guide

1. Clone or download the repository.
2. Open a terminal in the project directory.
3. Create a virtual environment:
   - Windows: `python -m venv venv`
   - Linux/Mac: `python3 -m venv venv`
4. Activate the virtual environment:
   - Windows: `venv\Scripts\activate`
   - Linux/Mac: `source venv/bin/activate`
5. Install dependencies:
   `pip install -r requirements.txt`

## Dataset
You can explore speech datasets like Mozilla Common Voice or LibriSpeech. Check the `notebooks/Speech_to_Text.ipynb` for examples on how to download and use a subset of Mozilla Common Voice.

## Project Structure
```text
Speech-to-Text-Transcription/
├── app.py                   # Main Streamlit app entry point
├── requirements.txt         # Project dependencies
├── README.md                # Project documentation
├── src/                     # Core source code
│   ├── preprocessing.py     # Audio processing (noise removal, resampling, etc.)
│   ├── speech_engine.py     # SpeechRecognition & Whisper implementations
│   └── utils.py             # Helper utilities (stats, exporters, etc.)
├── pages/                   # Streamlit sub-pages
│   ├── Home.py              # Main dashboard
│   └── About.py             # About page
├── notebooks/               # Data exploration notebooks
│   └── Speech_to_Text.ipynb
├── data/                    # Sample audio folder
├── models/                  # Local model cache folder
├── assets/                  # UI assets
└── outputs/                 # Transcription outputs
```

## How to Run

1. Ensure your virtual environment is activated.
2. Run the Streamlit application:
   `streamlit run app.py`
3. A browser window will automatically open at `http://localhost:8501`.

## Future Improvements
- Add Speaker Diarization (identify who is speaking).
- Support larger Whisper models for better accuracy.
- Improve noise reduction using advanced deep learning filters.

## License
MIT License

## Author
Created by [Your Name]
