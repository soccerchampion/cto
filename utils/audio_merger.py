import wave
import numpy as np
from pathlib import Path
from typing import List


class AudioMerger:
    def __init__(self, sample_rate: int = 22050, channels: int = 1, sample_width: int = 2):
        self.sample_rate = sample_rate
        self.channels = channels
        self.sample_width = sample_width

    def merge_wav_files(self, input_files: List[str], output_file: str, pause_samples: int = 4410) -> bool:
        try:
            if not input_files:
                return False

            merged_audio = []
            pause_audio = np.zeros(pause_samples, dtype=np.int16)

            for i, file_path in enumerate(input_files):
                if not Path(file_path).exists():
                    continue

                with wave.open(file_path, 'rb') as wav_file:
                    audio_data = wav_file.readframes(wav_file.getnframes())
                    audio_array = np.frombuffer(audio_data, dtype=np.int16)
                    merged_audio.append(audio_array)
                    
                    if i < len(input_files) - 1:
                        merged_audio.append(pause_audio)

            if not merged_audio:
                return False

            final_audio = np.concatenate(merged_audio)

            with wave.open(output_file, 'wb') as output_wav:
                output_wav.setnchannels(self.channels)
                output_wav.setsampwidth(self.sample_width)
                output_wav.setframerate(self.sample_rate)
                output_wav.writeframes(final_audio.tobytes())

            return True

        except Exception as e:
            print(f"Error merging audio files: {e}")
            return False

    def get_audio_duration(self, file_path: str) -> float:
        try:
            with wave.open(file_path, 'rb') as wav_file:
                frames = wav_file.getnframes()
                rate = wav_file.getframerate()
                duration = frames / float(rate)
                return duration
        except Exception:
            return 0.0

    def validate_wav_file(self, file_path: str) -> bool:
        try:
            with wave.open(file_path, 'rb') as wav_file:
                return wav_file.getnframes() > 0
        except Exception:
            return False
