# Quick Start Guide

Get up and running with Piper TTS in 5 minutes!

## Installation (2 minutes)

```bash
# 1. Install Python dependencies
pip install -r requirements.txt

# 2. Download voice models (optional but recommended)
python download_models.py

# 3. Verify installation
python test_app.py
```

## First Run (1 minute)

```bash
# Launch the application
python main.py
```

## Generate Your First Audio (2 minutes)

### Step 1: Add Text
- Click in the text area
- Paste your text or click "Load from File"
- Use `sample_text.txt` for testing

### Step 2: Configure
- Select a voice from dropdown (try "Lessac" first)
- Adjust speed if needed (1.00x is default)
- Choose output directory

### Step 3: Generate
- Click the big green "Generate Audio" button
- Watch the progress bar
- Wait for completion message

### Step 4: Listen
- Navigate to output directory
- Find `piper_tts_TIMESTAMP.wav`
- Play in your favorite audio player

## That's It!

You've created your first AI-generated audio. 🎉

## Need Help?

- **Quick questions**: Check USAGE.md
- **Installation issues**: See INSTALLATION.md
- **Technical details**: Read ARCHITECTURE.md

## Common First-Time Issues

**Issue**: No audio generated
- **Fix**: Models might not be downloaded. Run `python download_models.py`

**Issue**: Application won't start
- **Fix**: Check Python version: `python --version` (need 3.10+)

**Issue**: Audio sounds weird
- **Fix**: Try a different voice model or adjust speed

## Pro Tips

1. **Test small first**: Generate 1 paragraph before processing a whole book
2. **Save settings**: Your preferences are automatically saved
3. **Use good text**: Proper punctuation = better audio
4. **Be patient**: Long texts take time (expect ~30 min for 100K chars)

## Next Steps

- Read USAGE.md for advanced features
- Experiment with different voices
- Process your first real project
- Share your feedback!

---

**Time to First Audio**: Under 5 minutes ⏱️

**Difficulty**: Beginner-friendly ⭐

**Support**: See full documentation in project root
