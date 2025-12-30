# Piper TTS Long-Form Audio Generator

A professional Windows desktop application for generating high-quality, natural-sounding speech audio from text using Piper TTS. Supports offline processing, long-form narration (100,000+ characters / 4+ hour audio), and professional voice-over use cases.

## Features

- **Long-form narration support**: Process 100,000+ characters without loss or truncation
- **Offline processing**: No internet connection required
- **High-quality audio**: WAV output (22050 Hz, 16-bit PCM, lossless)
- **Professional voice control**: Speed, quality, and voice model selection
- **Multi-threaded processing**: Responsive UI with real-time progress tracking
- **Natural pauses**: Automatic pause insertion at punctuation and paragraphs
- **Stable processing**: Handle multi-hour generation without crashes

## Requirements

- Python 3.10+
- Windows (primary target, cross-platform architecture)
- 4 GB RAM minimum (8 GB+ recommended for long-form content)

## Installation

1. Clone the repository:
```bash
git clone <repository-url>
cd piper-tts-windows
```

2. Create a virtual environment:
```bash
python -m venv venv
venv\Scripts\activate  # Windows
```

3. Install dependencies:
```bash
pip install -r requirements.txt
```

4. Download Piper TTS models:
```bash
python download_models.py
```

## Usage

Run the application:
```bash
python main.py
```

### Basic Workflow

1. Enter or paste text (supports 100,000+ characters)
2. Select a voice model from the dropdown
3. Adjust speed (0.9x - 1.05x) if needed
4. Choose output directory
5. Click "Generate Audio"
6. Monitor progress in real-time
7. Find your WAV file in the output directory

## Architecture

- `main.py`: Application entry point
- `ui/`: PyQt6 UI components
- `backend/`: Piper TTS integration and audio processing
- `utils/`: Text chunking, audio merging, configuration

## Future Features

- Multi-speaker support
- Chapter-wise audio export
- Batch file processing
- Pause/Resume with state persistence
- Multi-language support (Arabic, Urdu, Hindi, etc.)

## License

MIT License
