# Installation Guide

## System Requirements

- **Operating System**: Windows 10/11 (primary), Linux, macOS (cross-platform compatible)
- **Python**: 3.10 or higher
- **RAM**: 4 GB minimum (8 GB+ recommended for long-form content)
- **Storage**: 500 MB for models, 100 MB for application

## Step-by-Step Installation

### 1. Install Python

Download and install Python 3.10+ from [python.org](https://www.python.org/downloads/)

During installation:
- ✓ Check "Add Python to PATH"
- ✓ Check "Install pip"

Verify installation:
```bash
python --version
pip --version
```

### 2. Clone or Download the Repository

```bash
git clone <repository-url>
cd piper-tts-windows
```

Or download and extract the ZIP file.

### 3. Create Virtual Environment (Recommended)

**Windows:**
```bash
python -m venv venv
venv\Scripts\activate
```

**Linux/macOS:**
```bash
python3 -m venv venv
source venv/bin/activate
```

### 4. Install Dependencies

```bash
pip install -r requirements.txt
```

This will install:
- PyQt6 (GUI framework)
- piper-tts (TTS engine)
- numpy (numerical processing)
- scipy (audio processing)

### 5. Download Voice Models

```bash
python download_models.py
```

This will download English voice models from Hugging Face. Models are saved to `./models/` directory.

**Note**: You can skip models that fail to download. The application will work with available models.

### 6. Test the Installation

```bash
python test_app.py
```

This runs a comprehensive test suite to verify all components work correctly.

### 7. Launch the Application

**Windows:**
```bash
run_windows.bat
```

Or:
```bash
python main.py
```

**Linux/macOS:**
```bash
python3 main.py
```

## Troubleshooting

### Issue: "No module named 'PyQt6'"

**Solution**: Reinstall PyQt6
```bash
pip install --upgrade PyQt6
```

### Issue: "piper command not found"

**Solution**: The application includes a fallback synthesis mode. It will generate audio even without the piper binary. For best quality, ensure piper-tts is properly installed:
```bash
pip install --force-reinstall piper-tts
```

### Issue: Application won't start

**Solution**: Check Python version and dependencies
```bash
python --version  # Should be 3.10+
pip list  # Verify all packages are installed
```

### Issue: Audio generation fails

**Solution**:
1. Verify models are downloaded: Check `./models/` directory
2. Try a different voice model
3. Check disk space in output directory
4. Review error messages in the application

### Issue: Slow performance

**Solution**:
1. Adjust thread count in config.json (default: 4)
2. Close other applications to free RAM
3. Use "medium" quality models instead of "high"
4. Process smaller text chunks

## Advanced Configuration

Edit `config.json` (created after first run):

```json
{
  "output_directory": "C:/Users/YourName/Documents/PiperTTS_Output",
  "default_voice": "en_US-lessac-medium",
  "default_speed": 1.0,
  "sample_rate": 22050,
  "chunk_size": 1000,
  "quality": "medium",
  "pause_duration_ms": 200,
  "thread_count": 4
}
```

**thread_count**: Number of parallel processing threads (2-8 recommended)
**chunk_size**: Characters per chunk (800-1500 recommended)
**pause_duration_ms**: Pause between chunks in milliseconds

## Updating the Application

```bash
git pull origin main
pip install -r requirements.txt --upgrade
```

## Uninstallation

1. Deactivate virtual environment: `deactivate`
2. Delete the application directory
3. Remove output files from your chosen output directory

## Getting Help

- Check README.md for usage instructions
- Review test_app.py output for diagnostics
- Check GitHub issues for known problems
