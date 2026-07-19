import os
import io
import tempfile
import numpy as np
import librosa
import librosa.display
import soundfile as sf
import matplotlib.pyplot as plt
from pydub import AudioSegment

class AudioPreprocessor:
    def __init__(self, target_sr=16000):
        self.target_sr = target_sr

    def load_audio(self, file_path_or_bytes):
        """
        Loads audio from a file path or bytes-like object.
        Automatically converts to the target sample rate and mono.
        """
        try:
            # We use librosa to load as it handles resampling and mono conversion well
            # However, for bytes (like from streamlit upload), we might need soundfile or pydub
            if isinstance(file_path_or_bytes, bytes):
                # Save bytes to a temporary file
                with tempfile.NamedTemporaryFile(delete=False, suffix=".wav") as temp_audio:
                    temp_audio.write(file_path_or_bytes)
                    temp_path = temp_audio.name
                
                # Load with pydub first to normalize formats (mp3, m4a, etc. to wav)
                audio = AudioSegment.from_file(temp_path)
                wav_io = io.BytesIO()
                audio.export(wav_io, format="wav")
                wav_io.seek(0)
                
                # Load with librosa for processing
                y, sr = librosa.load(wav_io, sr=self.target_sr, mono=True)
                os.remove(temp_path)
                return y, sr
            else:
                # Direct file path loading
                y, sr = librosa.load(file_path_or_bytes, sr=self.target_sr, mono=True)
                return y, sr
        except Exception as e:
            raise RuntimeError(f"Error loading audio: {e}")

    def normalize_volume(self, y):
        """
        Normalizes the audio volume to have a max amplitude of 1.0.
        """
        if len(y) == 0:
            return y
        return librosa.util.normalize(y)

    def remove_silence(self, y, top_db=20):
        """
        Trims leading and trailing silence from an audio signal.
        """
        y_trimmed, index = librosa.effects.trim(y, top_db=top_db)
        return y_trimmed

    def remove_noise(self, y, sr=16000):
        """
        A basic noise reduction approach.
        Applies a median filter or spectral gating to reduce background noise.
        Note: True noise reduction requires specialized libraries (like noisereduce), 
        but we can implement a basic high-pass filter using librosa/scipy.
        For simplicity and performance, we'll apply a pre-emphasis filter.
        """
        # Pre-emphasis filter to boost high frequencies and balance the spectrum
        y_filtered = librosa.effects.preemphasis(y)
        return y_filtered

    def preprocess(self, file_path_or_bytes):
        """
        Executes the full preprocessing pipeline.
        Returns the preprocessed audio array and sample rate.
        """
        y, sr = self.load_audio(file_path_or_bytes)
        y = self.normalize_volume(y)
        y = self.remove_silence(y)
        y = self.remove_noise(y, sr)
        return y, sr

    def save_audio(self, y, sr, output_path):
        """
        Saves the processed audio array to a WAV file.
        """
        sf.write(output_path, y, sr)

    def plot_waveform(self, y, sr, title="Waveform"):
        """
        Generates a waveform plot.
        Returns a matplotlib figure.
        """
        fig, ax = plt.subplots(figsize=(10, 4))
        librosa.display.waveshow(y, sr=sr, ax=ax, color="blue", alpha=0.6)
        ax.set_title(title)
        ax.set_xlabel("Time (s)")
        ax.set_ylabel("Amplitude")
        plt.tight_layout()
        return fig

    def plot_spectrogram(self, y, sr, title="Spectrogram"):
        """
        Generates a Mel-frequency spectrogram plot.
        Returns a matplotlib figure.
        """
        fig, ax = plt.subplots(figsize=(10, 4))
        # Compute Mel spectrogram
        S = librosa.feature.melspectrogram(y=y, sr=sr, n_mels=128)
        # Convert to log scale (dB)
        S_dB = librosa.power_to_db(S, ref=np.max)
        img = librosa.display.specshow(S_dB, x_axis='time', y_axis='mel', sr=sr, ax=ax)
        fig.colorbar(img, ax=ax, format="%+2.0f dB")
        ax.set_title(title)
        plt.tight_layout()
        return fig
