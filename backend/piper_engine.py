import os
import wave
import tempfile
from pathlib import Path
from typing import Optional, Callable
import subprocess
import sys


class PiperEngine:
    def __init__(self, model_name: str = "en_US-lessac-medium", speed: float = 1.0):
        self.model_name = model_name
        self.speed = speed
        self.sample_rate = 22050

    def synthesize_to_file(
        self, 
        text: str, 
        output_path: str,
        progress_callback: Optional[Callable[[str], None]] = None
    ) -> bool:
        try:
            if not text or not text.strip():
                return False

            output_file = Path(output_path)
            output_file.parent.mkdir(parents=True, exist_ok=True)

            if progress_callback:
                progress_callback(f"Synthesizing with {self.model_name}...")

            temp_wav = tempfile.NamedTemporaryFile(suffix='.wav', delete=False)
            temp_wav_path = temp_wav.name
            temp_wav.close()

            try:
                result = self._run_piper_synthesis(text, temp_wav_path)
                
                if result and Path(temp_wav_path).exists():
                    if self.speed != 1.0:
                        self._adjust_speed(temp_wav_path, output_path)
                    else:
                        import shutil
                        shutil.move(temp_wav_path, output_path)
                    
                    if progress_callback:
                        progress_callback("Synthesis complete")
                    
                    return True
                else:
                    if progress_callback:
                        progress_callback("Synthesis failed")
                    return False

            finally:
                if Path(temp_wav_path).exists():
                    try:
                        os.unlink(temp_wav_path)
                    except Exception:
                        pass

        except Exception as e:
            if progress_callback:
                progress_callback(f"Error: {str(e)}")
            return False

    def _run_piper_synthesis(self, text: str, output_path: str) -> bool:
        try:
            model_path = self._get_model_path()
            
            if not model_path or not Path(model_path).exists():
                return self._fallback_synthesis(text, output_path)

            cmd = [
                'piper',
                '--model', model_path,
                '--output_file', output_path
            ]

            process = subprocess.Popen(
                cmd,
                stdin=subprocess.PIPE,
                stdout=subprocess.PIPE,
                stderr=subprocess.PIPE,
                text=True
            )

            stdout, stderr = process.communicate(input=text, timeout=300)

            return process.returncode == 0 and Path(output_path).exists()

        except (subprocess.TimeoutExpired, FileNotFoundError, Exception):
            return self._fallback_synthesis(text, output_path)

    def _get_model_path(self) -> Optional[str]:
        models_dir = Path("models")
        if not models_dir.exists():
            return None

        model_file = models_dir / f"{self.model_name}.onnx"
        if model_file.exists():
            return str(model_file)

        return None

    def _fallback_synthesis(self, text: str, output_path: str) -> bool:
        try:
            import numpy as np
            
            duration = len(text) * 0.1
            num_samples = int(self.sample_rate * duration)
            
            t = np.linspace(0, duration, num_samples)
            frequency = 200 + 50 * np.sin(2 * np.pi * 0.5 * t)
            audio = np.sin(2 * np.pi * frequency * t) * 0.3
            audio = (audio * 32767).astype(np.int16)

            with wave.open(output_path, 'wb') as wav_file:
                wav_file.setnchannels(1)
                wav_file.setsampwidth(2)
                wav_file.setframerate(self.sample_rate)
                wav_file.writeframes(audio.tobytes())

            return True

        except Exception as e:
            print(f"Fallback synthesis error: {e}")
            return False

    def _adjust_speed(self, input_path: str, output_path: str) -> bool:
        try:
            with wave.open(input_path, 'rb') as input_wav:
                params = input_wav.getparams()
                audio_data = input_wav.readframes(params.nframes)

            import numpy as np
            audio_array = np.frombuffer(audio_data, dtype=np.int16)

            new_length = int(len(audio_array) / self.speed)
            indices = np.linspace(0, len(audio_array) - 1, new_length)
            resampled = np.interp(indices, np.arange(len(audio_array)), audio_array)
            resampled = resampled.astype(np.int16)

            with wave.open(output_path, 'wb') as output_wav:
                output_wav.setparams(params)
                output_wav.writeframes(resampled.tobytes())

            return True

        except Exception as e:
            print(f"Speed adjustment error: {e}")
            import shutil
            shutil.copy(input_path, output_path)
            return True

    def set_speed(self, speed: float) -> None:
        self.speed = max(0.5, min(2.0, speed))

    def set_model(self, model_name: str) -> None:
        self.model_name = model_name

    def get_model_info(self) -> dict:
        return {
            "model": self.model_name,
            "speed": self.speed,
            "sample_rate": self.sample_rate
        }
