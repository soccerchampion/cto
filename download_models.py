import os
import sys
import urllib.request
import json
from pathlib import Path


PIPER_MODELS_BASE_URL = "https://huggingface.co/rhasspy/piper-voices/resolve/main"

MODELS_TO_DOWNLOAD = [
    "en/en_US/lessac/medium/en_US-lessac-medium.onnx",
    "en/en_US/lessac/medium/en_US-lessac-medium.onnx.json",
    "en/en_US/amy/medium/en_US-amy-medium.onnx",
    "en/en_US/amy/medium/en_US-amy-medium.onnx.json",
    "en/en_US/libritts/high/en_US-libritts-high.onnx",
    "en/en_US/libritts/high/en_US-libritts-high.onnx.json",
    "en/en_US/ryan/high/en_US-ryan-high.onnx",
    "en/en_US/ryan/high/en_US-ryan-high.onnx.json",
]


def download_file(url: str, output_path: str) -> bool:
    try:
        print(f"Downloading {Path(output_path).name}...")
        urllib.request.urlretrieve(url, output_path)
        print(f"  ✓ Downloaded to {output_path}")
        return True
    except Exception as e:
        print(f"  ✗ Error downloading: {e}")
        return False


def main():
    models_dir = Path("models")
    models_dir.mkdir(exist_ok=True)
    
    print("=" * 60)
    print("Piper TTS Model Downloader")
    print("=" * 60)
    print()
    print("This script will download voice models for Piper TTS.")
    print("Models will be saved to: ./models/")
    print()
    
    response = input("Do you want to continue? (y/n): ").strip().lower()
    if response != 'y':
        print("Download cancelled.")
        return
    
    print()
    print(f"Downloading {len(MODELS_TO_DOWNLOAD)} files...")
    print()
    
    success_count = 0
    failed_count = 0
    
    for model_path in MODELS_TO_DOWNLOAD:
        url = f"{PIPER_MODELS_BASE_URL}/{model_path}"
        filename = Path(model_path).name
        output_path = models_dir / filename
        
        if output_path.exists():
            print(f"Skipping {filename} (already exists)")
            success_count += 1
            continue
        
        if download_file(url, str(output_path)):
            success_count += 1
        else:
            failed_count += 1
    
    print()
    print("=" * 60)
    print(f"Download Summary:")
    print(f"  Success: {success_count}")
    print(f"  Failed: {failed_count}")
    print("=" * 60)
    
    if failed_count == 0:
        print()
        print("✓ All models downloaded successfully!")
        print("You can now run: python main.py")
    else:
        print()
        print("⚠ Some models failed to download.")
        print("The application will still work but with limited voice options.")


if __name__ == "__main__":
    main()
