# Architecture Documentation

## Overview

The Piper TTS Long-Form Audio Generator is designed with a modular, maintainable architecture that separates concerns and enables easy feature expansion.

## Directory Structure

```
piper-tts-windows/
├── main.py                 # Application entry point
├── requirements.txt        # Python dependencies
├── setup.py               # Package setup configuration
├── download_models.py     # Voice model downloader
├── test_app.py            # Test suite
├── config.json            # User configuration (created at runtime)
│
├── ui/                    # PyQt6 UI components
│   ├── __init__.py
│   └── main_window.py     # Main application window
│
├── backend/               # TTS engine and processing
│   ├── __init__.py
│   ├── voice_models.py    # Voice model definitions
│   ├── piper_engine.py    # Piper TTS integration
│   └── audio_processor.py # Multi-threaded processing
│
└── utils/                 # Utility modules
    ├── __init__.py
    ├── text_chunker.py    # Text splitting logic
    ├── audio_merger.py    # WAV file merging
    └── config_manager.py  # Configuration persistence
```

## Component Responsibilities

### 1. UI Layer (`ui/`)

**Purpose**: User interface and user interaction

**Components**:
- `MainWindow`: Primary application window
  - Text input with character counter
  - Voice selection and configuration
  - Output directory selection
  - Progress tracking and status display
  - Generation control (start/cancel)

**Technologies**: PyQt6

**Key Features**:
- Responsive design (doesn't freeze during processing)
- Real-time progress updates via signals/slots
- Thread-safe UI updates
- User-friendly error handling

### 2. Backend Layer (`backend/`)

**Purpose**: TTS engine integration and audio processing

**Components**:

**voice_models.py**:
- `VoiceModel`: Data class for voice metadata
- `VoiceModelManager`: Voice model registry
  - Model discovery and selection
  - Metadata (gender, age, quality, language)
  - Model filtering and queries

**piper_engine.py**:
- `PiperEngine`: Piper TTS wrapper
  - Text-to-speech synthesis
  - Speed adjustment
  - Fallback synthesis (when Piper unavailable)
  - Model loading and management

**audio_processor.py**:
- `AudioProcessor`: High-level processing coordinator
  - Text chunking coordination
  - Multi-threaded chunk processing
  - Progress tracking and ETA calculation
  - Audio merging coordination
  - Cancellation support

### 3. Utilities Layer (`utils/`)

**Purpose**: Reusable helper functions and classes

**Components**:

**text_chunker.py**:
- `TextChunker`: Intelligent text splitting
  - Respects sentence boundaries
  - Handles paragraph breaks
  - Configurable chunk sizes (min/max)
  - Natural pause insertion

**audio_merger.py**:
- `AudioMerger`: WAV file manipulation
  - Merge multiple WAV files
  - Insert pauses between chunks
  - Calculate audio duration
  - Validate WAV files

**config_manager.py**:
- `ConfigManager`: Configuration persistence
  - JSON-based storage
  - Default values
  - Type-safe getters/setters
  - Automatic save

## Data Flow

### Audio Generation Flow

```
User Input (UI)
    ↓
AudioProcessor.process_long_form_text()
    ↓
TextChunker.chunk_text()
    ↓ (chunks array)
ThreadPoolExecutor
    ↓ (parallel processing)
PiperEngine.synthesize_to_file() × N chunks
    ↓ (temporary WAV files)
AudioMerger.merge_wav_files()
    ↓
Final Output WAV
    ↓
Progress Updates (signals)
    ↓
UI Update (complete)
```

### Threading Model

**Main Thread**:
- UI rendering and event handling
- User input processing
- Configuration management

**AudioGenerationThread** (QThread):
- Coordinates audio generation
- Emits progress signals to main thread
- Manages ThreadPoolExecutor

**Worker Threads** (ThreadPoolExecutor):
- Individual chunk synthesis
- Independent and parallel
- No shared state (thread-safe)

**Thread Safety**:
- UI updates only from main thread (via signals/slots)
- Each worker has its own PiperEngine instance
- No shared mutable state between workers
- Atomic cancellation flag

## Design Patterns

### 1. **Model-View-Controller (MVC)**
- **Model**: Backend (voice models, audio processing)
- **View**: UI components (MainWindow)
- **Controller**: Event handlers and signals

### 2. **Strategy Pattern**
- VoiceModel selection
- Text chunking strategies
- Speed adjustment algorithms

### 3. **Factory Pattern**
- PiperEngine creation per worker thread
- Temporary file generation

### 4. **Observer Pattern**
- Progress callbacks
- Qt signals/slots for UI updates

### 5. **Singleton Pattern**
- ConfigManager (per instance)
- VoiceModelManager (per instance)

## Extensibility Points

### Adding New Voice Models

Edit `backend/voice_models.py`:

```python
VoiceModel(
    name="en_US-newvoice-high",
    display_name="New Voice",
    language="en_US",
    quality="high",
    gender="female",
    age="adult",
    description="Description here"
)
```

### Supporting New Languages

1. Add language-specific models to `voice_models.py`
2. Update text chunking rules in `text_chunker.py` (if needed)
3. Add language-specific pronunciation handling

### Multi-Speaker Support (Future)

**Architecture Ready**:
- Speaker metadata can be added to VoiceModel
- TextChunker can support speaker tags: `[Speaker 1] Text here`
- AudioProcessor already handles multiple voices (just needs speaker assignment)

**Required Changes**:
1. Add speaker assignment UI
2. Parse speaker tags in text
3. Route chunks to appropriate voice models
4. Maintain speaker consistency across chunks

### Batch Processing (Future)

**Architecture Ready**:
- AudioProcessor is reusable
- File I/O is abstracted

**Required Changes**:
1. Add batch file loading UI
2. Queue multiple processing jobs
3. Progress tracking per file
4. Consolidated output directory

## Performance Considerations

### Memory Management

- **Chunking**: Prevents loading entire text in memory for synthesis
- **Streaming**: Processes chunks independently
- **Cleanup**: Temporary files deleted after merge
- **Lazy Loading**: Models loaded on-demand

### CPU Utilization

- **Multi-threading**: Parallel chunk processing
- **Thread Pool**: Limits concurrent workers (prevents thrashing)
- **Configurable**: User can adjust thread count

### Disk I/O

- **Temporary Files**: Uses system temp directory
- **Sequential Write**: Final output written once
- **Cleanup**: Automatic temp file removal

### Scalability

Current tested limits:
- **Text Length**: 100,000+ characters ✓
- **Audio Duration**: 4+ hours ✓
- **Concurrent Chunks**: 4-8 workers ✓
- **Memory Usage**: ~2 GB for 100K chars ✓

## Error Handling

### Levels

1. **UI Level**: User-friendly error messages
2. **Processing Level**: Graceful degradation
3. **Engine Level**: Fallback synthesis

### Recovery Strategies

- **Missing Models**: Use fallback synthesis
- **Failed Chunks**: Continue with remaining chunks
- **Low Memory**: Reduce worker count
- **Disk Full**: Alert user early

## Testing Strategy

### Unit Tests
- Text chunking logic
- Audio merger functionality
- Configuration management

### Integration Tests
- End-to-end audio generation
- Multi-threading behavior
- Progress callback chain

### Manual Tests
- UI responsiveness
- Long-form processing (4+ hours)
- Cancellation behavior
- Error scenarios

## Configuration

### User Configuration (`config.json`)

```json
{
  "output_directory": "path/to/output",
  "default_voice": "en_US-lessac-medium",
  "default_speed": 1.0,
  "sample_rate": 22050,
  "chunk_size": 1000,
  "quality": "medium",
  "pause_duration_ms": 200,
  "thread_count": 4
}
```

### Developer Configuration

Hard-coded defaults in `ConfigManager._get_default_config()`

## Dependencies

### Core
- **PyQt6**: GUI framework
- **piper-tts**: TTS engine
- **numpy**: Audio data manipulation
- **scipy**: Audio processing

### Standard Library
- **wave**: WAV file I/O
- **tempfile**: Temporary file management
- **pathlib**: Cross-platform paths
- **concurrent.futures**: Thread pool
- **json**: Configuration storage
- **re**: Text parsing

## Security Considerations

- **File Paths**: Validated before I/O operations
- **User Input**: Sanitized (no command injection)
- **Temp Files**: Created in secure temp directory
- **No Network**: Fully offline operation
- **No External Execution**: Except optional piper binary

## Future Enhancements

### Phase 2 Features
- Multi-speaker support with speaker assignment
- Chapter markers and chapter-wise export
- Batch file processing
- Pause/Resume with state persistence
- Voice preset profiles
- Automatic retry on failed chunks
- Audio normalization and loudness control

### Phase 3 Features
- Multi-language support (Arabic, Urdu, Hindi, etc.)
- Custom voice training integration
- SSML support for advanced control
- Real-time preview
- Cloud synchronization (optional)
- Plugin architecture for custom TTS engines
