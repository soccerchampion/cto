import os
import tempfile
from pathlib import Path
from typing import List, Callable, Optional
from concurrent.futures import ThreadPoolExecutor, as_completed
import time

from backend.piper_engine import PiperEngine
from utils.text_chunker import TextChunker
from utils.audio_merger import AudioMerger


class AudioProcessor:
    def __init__(
        self, 
        model_name: str = "en_US-lessac-medium",
        speed: float = 1.0,
        sample_rate: int = 22050,
        max_workers: int = 4
    ):
        self.model_name = model_name
        self.speed = speed
        self.sample_rate = sample_rate
        self.max_workers = max_workers
        
        self.text_chunker = TextChunker()
        self.audio_merger = AudioMerger(sample_rate=sample_rate)
        self.piper_engine = PiperEngine(model_name=model_name, speed=speed)
        
        self.is_cancelled = False

    def process_long_form_text(
        self,
        text: str,
        output_path: str,
        progress_callback: Optional[Callable[[int, int, str], None]] = None
    ) -> bool:
        try:
            self.is_cancelled = False
            
            if not text or not text.strip():
                if progress_callback:
                    progress_callback(0, 0, "Error: Empty text provided")
                return False

            if progress_callback:
                progress_callback(0, 0, "Chunking text...")
            
            chunks = self.text_chunker.chunk_text(text)
            total_chunks = len(chunks)
            
            if total_chunks == 0:
                if progress_callback:
                    progress_callback(0, 0, "Error: No chunks created")
                return False

            if progress_callback:
                progress_callback(0, total_chunks, f"Processing {total_chunks} chunks...")

            temp_dir = tempfile.mkdtemp(prefix="piper_tts_")
            temp_files = []

            try:
                with ThreadPoolExecutor(max_workers=self.max_workers) as executor:
                    futures = []
                    
                    for i, chunk in enumerate(chunks):
                        if self.is_cancelled:
                            break
                        
                        temp_file = os.path.join(temp_dir, f"chunk_{i:04d}.wav")
                        temp_files.append(temp_file)
                        
                        future = executor.submit(
                            self._process_chunk,
                            chunk,
                            temp_file,
                            i,
                            total_chunks
                        )
                        futures.append((i, future))

                    completed_count = 0
                    start_time = time.time()

                    for chunk_index, future in futures:
                        if self.is_cancelled:
                            break

                        try:
                            success = future.result(timeout=300)
                            
                            if not success:
                                if progress_callback:
                                    progress_callback(
                                        completed_count,
                                        total_chunks,
                                        f"Warning: Chunk {chunk_index + 1} failed"
                                    )
                        
                        except Exception as e:
                            if progress_callback:
                                progress_callback(
                                    completed_count,
                                    total_chunks,
                                    f"Error processing chunk {chunk_index + 1}: {str(e)}"
                                )

                        completed_count += 1
                        
                        if progress_callback:
                            elapsed = time.time() - start_time
                            avg_time_per_chunk = elapsed / completed_count
                            remaining_chunks = total_chunks - completed_count
                            eta_seconds = int(avg_time_per_chunk * remaining_chunks)
                            eta_minutes = eta_seconds // 60
                            
                            progress_callback(
                                completed_count,
                                total_chunks,
                                f"Processing... ETA: {eta_minutes}m {eta_seconds % 60}s"
                            )

                if self.is_cancelled:
                    if progress_callback:
                        progress_callback(completed_count, total_chunks, "Cancelled")
                    return False

                if progress_callback:
                    progress_callback(total_chunks, total_chunks, "Merging audio chunks...")

                valid_files = [f for f in temp_files if Path(f).exists()]
                
                if not valid_files:
                    if progress_callback:
                        progress_callback(total_chunks, total_chunks, "Error: No valid audio chunks")
                    return False

                success = self.audio_merger.merge_wav_files(valid_files, output_path)

                if success:
                    duration = self.audio_merger.get_audio_duration(output_path)
                    if progress_callback:
                        progress_callback(
                            total_chunks,
                            total_chunks,
                            f"Complete! Duration: {duration:.1f}s ({duration/60:.1f}m)"
                        )
                    return True
                else:
                    if progress_callback:
                        progress_callback(total_chunks, total_chunks, "Error: Failed to merge audio")
                    return False

            finally:
                self._cleanup_temp_files(temp_dir)

        except Exception as e:
            if progress_callback:
                progress_callback(0, 0, f"Error: {str(e)}")
            return False

    def _process_chunk(self, text: str, output_path: str, chunk_index: int, total_chunks: int) -> bool:
        try:
            engine = PiperEngine(model_name=self.model_name, speed=self.speed)
            return engine.synthesize_to_file(text, output_path)
        except Exception as e:
            print(f"Error processing chunk {chunk_index}: {e}")
            return False

    def _cleanup_temp_files(self, temp_dir: str) -> None:
        try:
            import shutil
            if Path(temp_dir).exists():
                shutil.rmtree(temp_dir, ignore_errors=True)
        except Exception as e:
            print(f"Error cleaning up temp files: {e}")

    def cancel(self) -> None:
        self.is_cancelled = True

    def set_model(self, model_name: str) -> None:
        self.model_name = model_name
        self.piper_engine.set_model(model_name)

    def set_speed(self, speed: float) -> None:
        self.speed = speed
        self.piper_engine.set_speed(speed)
