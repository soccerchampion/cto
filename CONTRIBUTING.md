# Contributing Guide

Thank you for your interest in contributing to Piper TTS Long-Form Audio Generator!

## Getting Started

### 1. Fork and Clone

```bash
git clone <your-fork-url>
cd piper-tts-windows
```

### 2. Set Up Development Environment

```bash
python -m venv venv
source venv/bin/activate  # Linux/macOS
venv\Scripts\activate     # Windows

pip install -r requirements.txt
pip install -r requirements-dev.txt  # If available
```

### 3. Run Tests

```bash
python test_app.py
```

All tests should pass before you start making changes.

## Development Workflow

### 1. Create a Branch

```bash
git checkout -b feature/your-feature-name
```

Branch naming conventions:
- `feature/`: New features
- `bugfix/`: Bug fixes
- `docs/`: Documentation updates
- `refactor/`: Code refactoring

### 2. Make Changes

Follow the project structure:
- **UI changes**: Edit files in `ui/`
- **Backend changes**: Edit files in `backend/`
- **Utilities**: Edit files in `utils/`
- **Tests**: Add tests in `test_app.py`

### 3. Test Your Changes

```bash
# Run all tests
python test_app.py

# Test the UI manually
python main.py
```

### 4. Commit Your Changes

```bash
git add .
git commit -m "feat: Add new feature description"
```

Commit message format:
- `feat:` New feature
- `fix:` Bug fix
- `docs:` Documentation
- `refactor:` Code refactoring
- `test:` Test updates
- `chore:` Maintenance tasks

### 5. Push and Create PR

```bash
git push origin feature/your-feature-name
```

Then create a Pull Request on GitHub.

## Code Style Guidelines

### Python Style

- Follow PEP 8
- Use 4 spaces for indentation
- Max line length: 100 characters
- Use meaningful variable names

### Type Hints

```python
def process_text(text: str, speed: float) -> bool:
    pass
```

### Docstrings

```python
def chunk_text(self, text: str) -> List[str]:
    """
    Split text into manageable chunks for TTS processing.
    
    Args:
        text: Input text to split
        
    Returns:
        List of text chunks
    """
    pass
```

### Imports

Organize imports:
```python
# Standard library
import os
import sys

# Third-party
import numpy as np
from PyQt6.QtWidgets import QWidget

# Local
from backend.piper_engine import PiperEngine
```

## Testing Guidelines

### Unit Tests

Add tests for new functionality:

```python
def test_new_feature():
    print("Testing new feature...")
    
    # Setup
    component = NewComponent()
    
    # Execute
    result = component.process()
    
    # Assert
    assert result is True, "Feature should work"
    
    print("  ✓ Test passed")
```

### Integration Tests

Test component interaction:

```python
def test_integration():
    processor = AudioProcessor()
    merger = AudioMerger()
    
    # Test that components work together
    result = processor.process(text)
    assert result is not None
```

### Manual Testing

Always test the UI manually:
1. Launch application
2. Test new feature through UI
3. Verify it works end-to-end
4. Test error cases

## Areas for Contribution

### High Priority

1. **Multi-Speaker Support**
   - Speaker role assignment
   - Voice consistency across chunks
   - UI for speaker configuration

2. **Batch Processing**
   - Multiple file processing
   - Queue management
   - Progress tracking per file

3. **Multi-Language Support**
   - Arabic voice models
   - Urdu voice models
   - Hindi voice models
   - Language-specific text processing

4. **State Persistence**
   - Save/resume generation
   - Session recovery
   - Checkpoint system

### Medium Priority

5. **Chapter Management**
   - Chapter markers
   - Chapter-wise export
   - Chapter navigation

6. **Audio Post-Processing**
   - Normalization
   - Loudness control
   - Noise reduction

7. **Voice Presets**
   - Save voice configurations
   - Load presets
   - Share presets

8. **Improved UI**
   - Dark mode
   - Keyboard shortcuts
   - Accessibility features

### Low Priority

9. **Cloud Integration**
   - Optional cloud sync
   - Model downloading
   - Backup/restore

10. **Plugin System**
    - Custom TTS engines
    - Custom post-processors
    - Plugin marketplace

## Architecture Considerations

### UI Thread Safety

Always use signals/slots for UI updates from worker threads:

```python
# Good
class WorkerThread(QThread):
    progress_signal = pyqtSignal(int)
    
    def run(self):
        self.progress_signal.emit(50)

# Bad - Direct UI update from worker
def run(self):
    self.progress_bar.setValue(50)  # Don't do this!
```

### Backend Separation

Keep backend independent of UI:

```python
# Good - Backend doesn't know about UI
def process_text(text: str, callback: Callable) -> bool:
    callback(0, "Starting...")
    return True

# Bad - Backend depends on UI
def process_text(text: str, progress_bar: QProgressBar) -> bool:
    progress_bar.setValue(50)  # Don't do this!
```

### Configuration Management

Use ConfigManager for all settings:

```python
config = ConfigManager()
value = config.get("setting_name", default_value)
config.set("setting_name", new_value)
config.save_config()
```

## Adding New Voice Models

1. Edit `backend/voice_models.py`
2. Add VoiceModel entry:

```python
VoiceModel(
    name="language_name-voice-quality",
    display_name="Voice Name (Language)",
    language="language_code",
    quality="low|medium|high",
    gender="male|female|mixed",
    age="young|adult|mature",
    description="Description of voice characteristics"
)
```

3. Test with download_models.py
4. Update documentation

## Adding New Features

### Step-by-Step Process

1. **Discuss**: Open an issue to discuss the feature
2. **Design**: Plan the implementation
3. **Implement**: Write the code
4. **Test**: Add and run tests
5. **Document**: Update relevant documentation
6. **PR**: Submit pull request

### Feature Checklist

- [ ] Code implemented
- [ ] Tests added
- [ ] Tests pass
- [ ] Documentation updated
- [ ] README updated (if needed)
- [ ] USAGE guide updated (if user-facing)
- [ ] ARCHITECTURE updated (if structural changes)
- [ ] Manually tested
- [ ] No regressions

## Bug Fixes

### Bug Report Format

When filing bugs, include:
- Python version
- Operating system
- Steps to reproduce
- Expected behavior
- Actual behavior
- Error messages/logs

### Bug Fix Process

1. Reproduce the bug
2. Write a failing test
3. Fix the bug
4. Verify test passes
5. Test manually
6. Submit PR with fix and test

## Documentation

### Types of Documentation

- **README.md**: Overview and quick start
- **INSTALLATION.md**: Setup instructions
- **USAGE.md**: User guide
- **ARCHITECTURE.md**: Technical details
- **CONTRIBUTING.md**: This file

### Documentation Standards

- Use clear, simple language
- Include code examples
- Add screenshots for UI features
- Keep documentation up-to-date
- Test all commands/examples

## Code Review Process

### Reviewers Check For

- Code quality and style
- Test coverage
- Documentation updates
- No breaking changes
- Performance implications
- Security considerations

### Author Responsibilities

- Respond to feedback promptly
- Make requested changes
- Keep PR focused and small
- Provide context in PR description
- Test thoroughly before submitting

## Release Process

1. Update version in setup.py
2. Update CHANGELOG.md
3. Run all tests
4. Create release tag
5. Build distribution
6. Upload to PyPI (if applicable)
7. Update documentation

## Community Guidelines

- Be respectful and professional
- Help newcomers
- Provide constructive feedback
- Credit contributors
- Follow Code of Conduct

## Questions?

- Open an issue for questions
- Check existing issues first
- Be specific and detailed
- Include relevant information

## Thank You!

Your contributions help make this project better for everyone. We appreciate your time and effort!
