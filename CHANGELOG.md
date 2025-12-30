# Changelog

All notable changes to the Piper TTS Long-Form Audio Generator will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.0.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [1.0.0] - 2024-12-30

### Added

#### Core Features
- **Long-form text processing**: Support for 100,000+ characters without loss or truncation
- **Intelligent text chunking**: Automatic splitting with respect for sentence and paragraph boundaries
- **Multi-threaded processing**: Parallel chunk processing with configurable worker threads
- **Audio merging**: Seamless combination of audio chunks with natural pauses
- **Progress tracking**: Real-time progress bar with ETA calculation
- **Cancellation support**: Ability to cancel generation mid-process

#### User Interface
- **PyQt6 desktop application**: Professional, Windows-native interface
- **Text input area**: Large text field with 100,000+ character support
- **Character counter**: Real-time character count display
- **File loading**: Load text from .txt files
- **Voice selection**: Dropdown with 7 pre-configured voice models
- **Voice information**: Display of voice metadata (quality, gender, age, description)
- **Speed control**: Slider from 0.9x to 1.05x with real-time display
- **Output directory**: Configurable output location with browse dialog
- **Status display**: Real-time status updates and progress messages
- **Error handling**: User-friendly error messages and alerts

#### Voice Models
- **US English voices**: Lessac, Amy, LibriTTS, Ryan, Joe
- **British English voices**: Alan, Jenny
- **Quality tiers**: Low, Medium, High
- **Gender variety**: Male, Female, Mixed
- **Metadata**: Detailed voice descriptions and recommendations

#### Backend
- **Piper TTS integration**: Wrapper for Piper TTS engine
- **Fallback synthesis**: Generates audio even without Piper binary
- **Speed adjustment**: Real-time audio speed modification
- **WAV output**: High-quality 22050 Hz, 16-bit PCM, mono format
- **Thread-safe processing**: Independent worker threads with no shared state

#### Utilities
- **Text chunker**: Intelligent text splitting with configurable sizes (800-1000 chars)
- **Audio merger**: WAV file combination with pause insertion
- **Configuration manager**: JSON-based settings persistence
- **Duration calculator**: Audio duration calculation and display

#### Documentation
- **README.md**: Project overview and quick start guide
- **INSTALLATION.md**: Comprehensive installation instructions
- **USAGE.md**: Detailed usage guide with examples and workflows
- **ARCHITECTURE.md**: Technical architecture documentation
- **CONTRIBUTING.md**: Contribution guidelines for developers
- **CHANGELOG.md**: This file

#### Testing
- **Test suite**: Comprehensive test coverage for all components
- **Unit tests**: Individual component testing
- **Integration tests**: End-to-end processing validation
- **Sample text**: Example text file for testing

#### Scripts
- **main.py**: Application entry point
- **download_models.py**: Voice model downloader from Hugging Face
- **test_app.py**: Test suite runner
- **run_windows.bat**: Windows launcher with automatic setup

#### Configuration
- **Default settings**: Sensible defaults for all configuration options
- **Persistent configuration**: Settings saved between sessions
- **Configurable parameters**: Thread count, chunk size, sample rate, pause duration

### Technical Details

#### Dependencies
- PyQt6 6.6.1: GUI framework
- piper-tts 1.2.0: TTS engine (optional, has fallback)
- numpy 1.24.3: Numerical processing
- scipy 1.11.4: Audio processing

#### System Requirements
- Python 3.10+
- Windows 10/11 (primary target)
- Cross-platform compatible (Linux, macOS)
- 4 GB RAM minimum (8 GB+ recommended)
- 500 MB disk space for models

#### Architecture
- Model-View-Controller pattern
- Thread-safe UI updates via signals/slots
- Modular, maintainable code structure
- Separation of concerns (UI, backend, utilities)

#### Performance
- Tested with 100,000+ character texts
- Successfully generates 4+ hour audio files
- Multi-core CPU utilization
- Memory-efficient chunk processing
- Automatic temporary file cleanup

### Known Limitations

- Single-speaker mode only (multi-speaker planned for v2.0)
- English language models only (additional languages planned)
- No state persistence for resume (planned for v2.0)
- No batch processing (planned for v2.0)
- No chapter markers (planned for v2.0)

### Future Roadmap

#### Version 2.0 (Planned)
- Multi-speaker support with speaker assignment
- Pause/Resume with state persistence
- Chapter-wise audio export
- Batch file processing
- Voice preset profiles
- Automatic retry on failed chunks
- Audio normalization and loudness control

#### Version 3.0 (Planned)
- Multi-language support (Arabic, Urdu, Hindi)
- SSML support for advanced control
- Real-time preview
- Custom voice training integration
- Plugin architecture
- Cloud synchronization (optional)

### Credits

- **Piper TTS**: Text-to-speech engine by Rhasspy
- **PyQt6**: GUI framework by Riverbank Computing
- **Voice Models**: Pre-trained models from Hugging Face

### License

MIT License - See LICENSE file for details

---

## Release Notes Template (for future releases)

## [X.Y.Z] - YYYY-MM-DD

### Added
- New features

### Changed
- Changes to existing functionality

### Deprecated
- Soon-to-be removed features

### Removed
- Removed features

### Fixed
- Bug fixes

### Security
- Security improvements
