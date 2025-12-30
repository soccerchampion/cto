#!/usr/bin/env python3
import sys
from pathlib import Path


def verify_project_structure():
    print("Verifying project structure...")
    
    required_files = [
        "main.py",
        "requirements.txt",
        "setup.py",
        ".gitignore",
        "README.md",
        "LICENSE",
        "INSTALLATION.md",
        "USAGE.md",
        "ARCHITECTURE.md",
        "CONTRIBUTING.md",
        "CHANGELOG.md",
        "download_models.py",
        "test_app.py",
        "sample_text.txt",
        "run_windows.bat",
    ]
    
    required_dirs = [
        "ui",
        "backend",
        "utils",
    ]
    
    required_modules = [
        "ui/__init__.py",
        "ui/main_window.py",
        "backend/__init__.py",
        "backend/voice_models.py",
        "backend/piper_engine.py",
        "backend/audio_processor.py",
        "utils/__init__.py",
        "utils/text_chunker.py",
        "utils/audio_merger.py",
        "utils/config_manager.py",
    ]
    
    all_ok = True
    
    for file in required_files:
        if Path(file).exists():
            print(f"  ✓ {file}")
        else:
            print(f"  ✗ {file} - MISSING")
            all_ok = False
    
    for directory in required_dirs:
        if Path(directory).is_dir():
            print(f"  ✓ {directory}/")
        else:
            print(f"  ✗ {directory}/ - MISSING")
            all_ok = False
    
    for module in required_modules:
        if Path(module).exists():
            print(f"  ✓ {module}")
        else:
            print(f"  ✗ {module} - MISSING")
            all_ok = False
    
    return all_ok


def verify_imports():
    print("\nVerifying Python imports...")
    
    try:
        import numpy
        print(f"  ✓ numpy {numpy.__version__}")
    except ImportError:
        print("  ✗ numpy - NOT INSTALLED")
        return False
    
    try:
        import scipy
        print(f"  ✓ scipy {scipy.__version__}")
    except ImportError:
        print("  ✗ scipy - NOT INSTALLED")
        return False
    
    try:
        from PyQt6 import QtCore
        print(f"  ✓ PyQt6 {QtCore.PYQT_VERSION_STR}")
    except ImportError:
        print("  ✗ PyQt6 - NOT INSTALLED")
        return False
    
    return True


def verify_modules():
    print("\nVerifying application modules...")
    
    try:
        from utils.text_chunker import TextChunker
        print("  ✓ TextChunker")
    except ImportError as e:
        print(f"  ✗ TextChunker - {e}")
        return False
    
    try:
        from utils.audio_merger import AudioMerger
        print("  ✓ AudioMerger")
    except ImportError as e:
        print(f"  ✗ AudioMerger - {e}")
        return False
    
    try:
        from utils.config_manager import ConfigManager
        print("  ✓ ConfigManager")
    except ImportError as e:
        print(f"  ✗ ConfigManager - {e}")
        return False
    
    try:
        from backend.voice_models import VoiceModelManager
        print("  ✓ VoiceModelManager")
    except ImportError as e:
        print(f"  ✗ VoiceModelManager - {e}")
        return False
    
    try:
        from backend.piper_engine import PiperEngine
        print("  ✓ PiperEngine")
    except ImportError as e:
        print(f"  ✗ PiperEngine - {e}")
        return False
    
    try:
        from backend.audio_processor import AudioProcessor
        print("  ✓ AudioProcessor")
    except ImportError as e:
        print(f"  ✗ AudioProcessor - {e}")
        return False
    
    try:
        from ui.main_window import MainWindow
        print("  ✓ MainWindow")
    except ImportError as e:
        print(f"  ✗ MainWindow - {e}")
        return False
    
    return True


def verify_documentation():
    print("\nVerifying documentation completeness...")
    
    docs = {
        "README.md": ["Features", "Installation", "Usage"],
        "INSTALLATION.md": ["Requirements", "Installation", "Troubleshooting"],
        "USAGE.md": ["Quick Start", "Advanced Usage", "Examples"],
        "ARCHITECTURE.md": ["Overview", "Components", "Data Flow"],
        "CONTRIBUTING.md": ["Getting Started", "Guidelines", "Testing"],
        "CHANGELOG.md": ["1.0.0", "Added", "Features"],
    }
    
    all_ok = True
    
    for doc, required_sections in docs.items():
        if not Path(doc).exists():
            print(f"  ✗ {doc} - MISSING")
            all_ok = False
            continue
        
        content = Path(doc).read_text()
        missing_sections = []
        
        for section in required_sections:
            if section.lower() not in content.lower():
                missing_sections.append(section)
        
        if missing_sections:
            print(f"  ⚠ {doc} - Missing sections: {', '.join(missing_sections)}")
        else:
            print(f"  ✓ {doc}")
    
    return all_ok


def verify_requirements():
    print("\nVerifying requirements.txt...")
    
    required_packages = ["PyQt6", "numpy", "scipy"]
    
    if not Path("requirements.txt").exists():
        print("  ✗ requirements.txt - MISSING")
        return False
    
    content = Path("requirements.txt").read_text()
    all_ok = True
    
    for package in required_packages:
        if package in content:
            print(f"  ✓ {package} listed")
        else:
            print(f"  ✗ {package} - NOT LISTED")
            all_ok = False
    
    return all_ok


def main():
    print("=" * 60)
    print("Piper TTS Project Verification")
    print("=" * 60)
    print()
    
    results = []
    
    results.append(("Project Structure", verify_project_structure()))
    results.append(("Python Imports", verify_imports()))
    results.append(("Application Modules", verify_modules()))
    results.append(("Documentation", verify_documentation()))
    results.append(("Requirements", verify_requirements()))
    
    print()
    print("=" * 60)
    print("Verification Summary")
    print("=" * 60)
    
    all_passed = True
    for name, passed in results:
        status = "✓ PASS" if passed else "✗ FAIL"
        print(f"{name}: {status}")
        if not passed:
            all_passed = False
    
    print("=" * 60)
    
    if all_passed:
        print()
        print("✓ Project verification complete!")
        print("  All checks passed successfully.")
        print()
        print("Next steps:")
        print("  1. Run tests: python test_app.py")
        print("  2. Download models: python download_models.py")
        print("  3. Launch app: python main.py")
        print()
        return 0
    else:
        print()
        print("✗ Project verification failed!")
        print("  Please fix the issues above.")
        print()
        return 1


if __name__ == "__main__":
    sys.exit(main())
