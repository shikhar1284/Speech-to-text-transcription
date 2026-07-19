import os
import time
import speech_recognition as sr
import whisper

class SpeechEngine:
    def __init__(self, model_type="speech_recognition", whisper_model_size="base"):
        self.model_type = model_type
        self.whisper_model_size = whisper_model_size
        self.whisper_model = None
        self.recognizer = sr.Recognizer()
        
        if self.model_type == "whisper":
            self.load_whisper_model()
            
    def load_whisper_model(self):
        """Loads the whisper model if not already loaded."""
        if self.whisper_model is None:
            # Load the whisper model. This might take a while on the first run.
            self.whisper_model = whisper.load_model(self.whisper_model_size)

    def transcribe_with_speech_recognition(self, audio_file_path):
        """
        Transcribes audio using the SpeechRecognition library (Google Web Speech API).
        Requires the audio file to be a WAV file.
        """
        text = ""
        start_time = time.time()
        try:
            with sr.AudioFile(audio_file_path) as source:
                audio_data = self.recognizer.record(source)
                # Using Google Web Speech API for simplicity and it's free
                text = self.recognizer.recognize_google(audio_data)
        except sr.UnknownValueError:
            text = "[SpeechEngine] Google Web Speech API could not understand the audio."
        except sr.RequestError as e:
            text = f"[SpeechEngine] Could not request results from Google Web Speech API; {e}"
        except Exception as e:
            text = f"[SpeechEngine] Error: {e}"
            
        end_time = time.time()
        processing_time = end_time - start_time
        return text, processing_time

    def transcribe_with_whisper(self, audio_file_path):
        """
        Transcribes audio using OpenAI's Whisper model locally.
        """
        self.load_whisper_model()
        text = ""
        start_time = time.time()
        try:
            # Whisper handles various audio formats, but providing the preprocessed WAV is best
            result = self.whisper_model.transcribe(audio_file_path)
            text = result["text"]
        except Exception as e:
            text = f"[SpeechEngine] Whisper Error: {e}"
            
        end_time = time.time()
        processing_time = end_time - start_time
        return text.strip(), processing_time

    def transcribe(self, audio_file_path):
        """
        Main method to trigger transcription based on the selected engine.
        """
        if self.model_type == "speech_recognition":
            return self.transcribe_with_speech_recognition(audio_file_path)
        elif self.model_type == "whisper":
            return self.transcribe_with_whisper(audio_file_path)
        else:
            raise ValueError(f"Unknown model type: {self.model_type}")
