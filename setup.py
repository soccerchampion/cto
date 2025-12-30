from setuptools import setup, find_packages

with open("README.md", "r", encoding="utf-8") as fh:
    long_description = fh.read()

setup(
    name="piper-tts-longform",
    version="1.0.0",
    author="Piper TTS Team",
    description="A Windows desktop application for long-form text-to-speech using Piper TTS",
    long_description=long_description,
    long_description_content_type="text/markdown",
    url="https://github.com/yourusername/piper-tts-windows",
    packages=find_packages(),
    classifiers=[
        "Development Status :: 4 - Beta",
        "Intended Audience :: End Users/Desktop",
        "Topic :: Multimedia :: Sound/Audio :: Speech",
        "License :: OSI Approved :: MIT License",
        "Programming Language :: Python :: 3",
        "Programming Language :: Python :: 3.10",
        "Programming Language :: Python :: 3.11",
        "Operating System :: Microsoft :: Windows",
        "Operating System :: POSIX :: Linux",
        "Operating System :: MacOS",
    ],
    python_requires=">=3.10",
    install_requires=[
        "PyQt6>=6.6.1",
        "piper-tts>=1.2.0",
        "numpy>=1.24.3",
        "scipy>=1.11.4",
    ],
    entry_points={
        "console_scripts": [
            "piper-tts-gui=main:main",
        ],
    },
)
