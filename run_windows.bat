@echo off
REM Piper TTS Long-Form Audio Generator - Windows Launcher

echo ====================================================
echo Piper TTS Long-Form Audio Generator
echo ====================================================
echo.

REM Check if virtual environment exists
if not exist "venv\" (
    echo Setting up virtual environment...
    python -m venv venv
    call venv\Scripts\activate.bat
    echo Installing dependencies...
    pip install -r requirements.txt
    echo.
    echo Setup complete!
    echo.
) else (
    call venv\Scripts\activate.bat
)

REM Check if models directory exists
if not exist "models\" (
    echo.
    echo Voice models not found!
    echo Please run: python download_models.py
    echo.
    pause
    exit /b
)

echo Starting application...
python main.py

pause
