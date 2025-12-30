# Usage Guide

## Quick Start

### 1. Launch the Application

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

### 2. Enter Your Text

You have three options:

**Option A: Type or Paste**
- Click in the text input area
- Type or paste your text directly
- The character counter updates in real-time

**Option B: Load from File**
- Click "Load from File"
- Select a `.txt` file
- The file content will appear in the input area

**Option C: Use Sample Text**
- Open `sample_text.txt` in the project directory
- Copy the contents
- Paste into the application

### 3. Select a Voice

Use the dropdown menu to choose from available voices:

- **Lessac (US English)**: Clear, professional female voice
- **Amy (US English)**: Natural, friendly female voice
- **LibriTTS (US English High)**: High quality mixed voice
- **Ryan (US English)**: Clear male voice for professional narration
- **Joe (US English)**: Natural male voice
- **Alan (British English)**: British accent male voice
- **Jenny (British English)**: British accent female voice

**Voice Information:**
- Quality: Low, Medium, or High
- Gender: Male, Female, or Mixed
- Age: Adult (most models)
- Description: Usage recommendations

### 4. Adjust Speed (Optional)

Use the speed slider to control narration pace:

- **0.90x**: 10% slower (more deliberate)
- **1.00x**: Normal speed (default)
- **1.05x**: 5% faster (more energetic)

**Recommendations:**
- **Audiobooks**: 0.95x - 1.00x
- **Podcasts**: 1.00x
- **Educational**: 0.90x - 0.95x
- **Quick overviews**: 1.05x

### 5. Choose Output Directory

- The default location is displayed
- Click "Browse" to change the output directory
- The directory will be created if it doesn't exist

### 6. Generate Audio

Click the large green "Generate Audio" button.

**What happens:**
1. Text is analyzed and split into chunks
2. Progress bar shows current status
3. ETA (estimated time) is displayed
4. Chunks are processed in parallel
5. Audio files are merged
6. Final file is saved

**During Generation:**
- The UI remains responsive
- You can see progress updates
- ETA updates as processing continues
- Use "Cancel" to stop if needed

### 7. Find Your Audio

When complete:
- A success message appears
- The file location is displayed
- Audio details (duration, size) are shown
- Navigate to the output directory to find your WAV file

**File Naming:**
- Format: `piper_tts_YYYYMMDD_HHMMSS.wav`
- Example: `piper_tts_20240615_143022.wav`

## Advanced Usage

### Processing Large Texts

For texts over 10,000 characters:

1. **Break into sections** (optional but recommended)
   - Process each section separately
   - Helps identify issues quickly
   - Easier to make corrections

2. **Monitor system resources**
   - Check available RAM
   - Close unnecessary applications
   - Allow adequate disk space

3. **Expected processing times**:
   - 10,000 chars: ~2-5 minutes
   - 50,000 chars: ~10-20 minutes
   - 100,000 chars: ~30-60 minutes
   - Times vary based on CPU and settings

### Batch Processing (Workaround)

Until batch processing is built-in:

1. Create multiple text files
2. Process each file separately
3. Rename output files to keep organized
4. Optionally merge files using audio editing software

### Voice Selection Tips

**For Audiobooks:**
- Use consistent voice throughout
- Medium or High quality models
- Speed: 0.95x - 1.00x
- Consider listener preferences (male/female)

**For Podcasts:**
- Match voice to content tone
- Normal speed (1.00x)
- Natural, conversational voices (Amy, Joe)

**For Educational Content:**
- Clear, authoritative voices (Lessac, Ryan)
- Slightly slower speed (0.90x - 0.95x)
- High quality for clarity

**For Storytelling:**
- Expressive voices
- Vary speed for dramatic effect
- Consider character alignment

### Text Formatting Best Practices

**Paragraphs:**
- Use blank lines between paragraphs
- Natural pauses will be inserted automatically

**Sentences:**
- Use proper punctuation (. ! ?)
- Pauses respect punctuation

**Lists:**
- Use numbered or bulleted lists
- Separate items with line breaks

**Dialogue:**
- Use quotation marks
- Consider speaker identification for multi-speaker (future)

**Numbers:**
- Spell out numbers for better pronunciation
- "Twenty three" instead of "23"

**Abbreviations:**
- Spell out for clarity
- "United States" instead of "U.S."
- "Doctor" instead of "Dr."

**Special Characters:**
- Avoid excessive special characters
- Use standard punctuation

### Output File Management

**Location:**
- Default: `Documents/PiperTTS_Output/`
- Customizable via "Browse" button
- Saved in configuration for next session

**Format:**
- WAV (lossless, uncompressed)
- 22050 Hz sample rate
- 16-bit PCM encoding
- Mono (1 channel)

**Post-Processing:**
- Import into audio editor (Audacity, Adobe Audition)
- Apply effects if needed (normalization, EQ)
- Convert to MP3/M4A for distribution
- Add metadata (title, artist, etc.)

### Troubleshooting Common Issues

**Issue: Text is cut off**
- **Cause**: Pasted text exceeded input limit
- **Solution**: Use "Load from File" for very large texts

**Issue: Audio sounds robotic**
- **Cause**: Low quality model or poor text formatting
- **Solution**: Try a higher quality voice, improve punctuation

**Issue: Generation is very slow**
- **Cause**: Too many threads or insufficient RAM
- **Solution**: Edit config.json, reduce thread_count to 2

**Issue: Pauses are too long/short**
- **Cause**: Default pause settings
- **Solution**: Edit config.json, adjust pause_duration_ms

**Issue: Wrong pronunciation**
- **Cause**: Abbreviations or special formatting
- **Solution**: Spell out words phonetically

**Issue: Application freezes**
- **Cause**: Very large text or system overload
- **Solution**: Restart, process smaller chunks, reduce thread count

**Issue: Audio file not found**
- **Cause**: Insufficient disk space or permission issues
- **Solution**: Check output directory permissions and available space

## Keyboard Shortcuts

- **Ctrl+V**: Paste text
- **Ctrl+A**: Select all text
- **Delete**: Clear selected text
- **Ctrl+O**: Load from file (when focused on load button)
- **Escape**: Cancel generation (when in progress)

## Configuration Tips

Edit `config.json` (created after first run):

**For faster processing:**
```json
{
  "thread_count": 8,
  "chunk_size": 800
}
```

**For better quality:**
```json
{
  "quality": "high",
  "sample_rate": 44100,
  "chunk_size": 1200
}
```

**For constrained systems:**
```json
{
  "thread_count": 2,
  "chunk_size": 600
}
```

## Performance Optimization

**CPU Optimization:**
- Set thread_count to number of CPU cores
- Don't exceed 8 threads (diminishing returns)
- Monitor CPU usage in Task Manager

**Memory Optimization:**
- Close other applications
- Reduce chunk_size if RAM is limited
- 4 GB RAM: thread_count = 2
- 8 GB RAM: thread_count = 4
- 16+ GB RAM: thread_count = 6-8

**Disk Optimization:**
- Ensure adequate free space (2x expected output size)
- Use SSD for faster I/O
- Clear old output files regularly

## Example Workflows

### Workflow 1: Single Audiobook Chapter

1. Prepare chapter text in notepad
2. Copy chapter title and content
3. Launch application
4. Paste text
5. Select appropriate voice (e.g., Lessac)
6. Set speed to 0.95x
7. Generate audio
8. Rename file to chapter number
9. Repeat for each chapter

### Workflow 2: Podcast Episode Script

1. Write script in text editor
2. Format with clear paragraphs
3. Load file into application
4. Choose conversational voice (Amy or Joe)
5. Keep speed at 1.00x
6. Generate audio
7. Import to audio editor
8. Add intro/outro music
9. Export as MP3

### Workflow 3: Educational Lecture

1. Transcribe or prepare lecture notes
2. Add clear section breaks
3. Load into application
4. Select clear, authoritative voice (Ryan)
5. Set speed to 0.90x for clarity
6. Generate audio
7. Review for accuracy
8. Re-generate sections if needed
9. Combine with presentation slides

### Workflow 4: Accessibility Content

1. Obtain text content (article, documentation)
2. Format for readability
3. Load into application
4. Select voice based on audience preference
5. Normal speed (1.00x)
6. Generate audio
7. Provide alongside written content
8. Consider multiple languages (future)

## Best Results Checklist

- ✓ Text is spell-checked and properly formatted
- ✓ Punctuation is correct and consistent
- ✓ Abbreviations are spelled out
- ✓ Numbers are written as words
- ✓ Paragraph breaks are clear
- ✓ Appropriate voice selected for content type
- ✓ Speed adjusted for audience
- ✓ Sufficient disk space available
- ✓ System resources available (RAM, CPU)
- ✓ Output directory is accessible

## Getting Help

**Documentation:**
- README.md: Overview and features
- INSTALLATION.md: Setup instructions
- ARCHITECTURE.md: Technical details
- This file: Usage guide

**Testing:**
- Run `python test_app.py` to verify installation
- Use `sample_text.txt` for testing

**Common Resources:**
- Piper TTS documentation
- PyQt6 documentation (for developers)
- Audio editing guides (Audacity, etc.)

## Tips for Professional Results

1. **Invest time in text preparation**
   - Clean, well-formatted text = better audio
   - Review and proofread before generation

2. **Test with small samples first**
   - Generate a paragraph to test voice/speed
   - Adjust settings before processing large text

3. **Consistent settings for series**
   - Use same voice for multi-part content
   - Keep speed consistent across episodes

4. **Post-processing matters**
   - Normalize audio levels
   - Remove clicks or pops
   - Add fade in/out

5. **Archive your settings**
   - Note which voice/speed you used
   - Keep for consistency in future projects

6. **Backup important output**
   - Copy final files to safe location
   - Consider cloud backup for valuable content
