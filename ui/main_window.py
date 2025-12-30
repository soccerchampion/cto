from PyQt6.QtWidgets import (
    QMainWindow, QWidget, QVBoxLayout, QHBoxLayout, 
    QTextEdit, QPushButton, QLabel, QComboBox, 
    QSlider, QProgressBar, QFileDialog, QLineEdit,
    QGroupBox, QMessageBox, QStatusBar
)
from PyQt6.QtCore import Qt, QThread, pyqtSignal
from PyQt6.QtGui import QFont
from pathlib import Path
import os
from datetime import datetime

from backend.audio_processor import AudioProcessor
from backend.voice_models import VoiceModelManager
from utils.config_manager import ConfigManager


class AudioGenerationThread(QThread):
    progress_updated = pyqtSignal(int, int, str)
    finished = pyqtSignal(bool, str)

    def __init__(self, processor, text, output_path):
        super().__init__()
        self.processor = processor
        self.text = text
        self.output_path = output_path

    def run(self):
        try:
            success = self.processor.process_long_form_text(
                self.text,
                self.output_path,
                progress_callback=self._progress_callback
            )
            
            if success:
                self.finished.emit(True, f"Audio saved to: {self.output_path}")
            else:
                self.finished.emit(False, "Audio generation failed")
        
        except Exception as e:
            self.finished.emit(False, f"Error: {str(e)}")

    def _progress_callback(self, current: int, total: int, message: str):
        self.progress_updated.emit(current, total, message)


class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        
        self.config_manager = ConfigManager()
        self.voice_manager = VoiceModelManager()
        self.audio_processor = None
        self.generation_thread = None
        
        self.init_ui()
        self.load_settings()

    def init_ui(self):
        self.setWindowTitle("Piper TTS - Long-Form Audio Generator")
        self.setMinimumSize(900, 700)

        central_widget = QWidget()
        self.setCentralWidget(central_widget)
        main_layout = QVBoxLayout(central_widget)
        main_layout.setSpacing(15)
        main_layout.setContentsMargins(20, 20, 20, 20)

        title_label = QLabel("Piper TTS Long-Form Audio Generator")
        title_font = QFont()
        title_font.setPointSize(16)
        title_font.setBold(True)
        title_label.setFont(title_font)
        title_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        main_layout.addWidget(title_label)

        text_group = QGroupBox("Text Input")
        text_layout = QVBoxLayout()
        
        self.text_input = QTextEdit()
        self.text_input.setPlaceholderText(
            "Enter or paste your text here...\n\n"
            "Supports 100,000+ characters for long-form narration.\n"
            "The text will be automatically chunked for optimal processing."
        )
        self.text_input.setMinimumHeight(200)
        self.text_input.textChanged.connect(self.update_char_count)
        text_layout.addWidget(self.text_input)

        self.char_count_label = QLabel("Characters: 0")
        text_layout.addWidget(self.char_count_label)

        button_row = QHBoxLayout()
        self.load_file_btn = QPushButton("Load from File")
        self.load_file_btn.clicked.connect(self.load_text_file)
        self.clear_btn = QPushButton("Clear")
        self.clear_btn.clicked.connect(self.clear_text)
        button_row.addWidget(self.load_file_btn)
        button_row.addWidget(self.clear_btn)
        button_row.addStretch()
        text_layout.addLayout(button_row)

        text_group.setLayout(text_layout)
        main_layout.addWidget(text_group)

        voice_group = QGroupBox("Voice Configuration")
        voice_layout = QVBoxLayout()

        voice_select_layout = QHBoxLayout()
        voice_select_layout.addWidget(QLabel("Voice Model:"))
        self.voice_combo = QComboBox()
        self.voice_combo.addItems(self.voice_manager.get_model_names())
        self.voice_combo.currentTextChanged.connect(self.update_voice_info)
        voice_select_layout.addWidget(self.voice_combo, 1)
        voice_layout.addLayout(voice_select_layout)

        self.voice_info_label = QLabel()
        self.voice_info_label.setWordWrap(True)
        voice_layout.addWidget(self.voice_info_label)

        speed_layout = QHBoxLayout()
        speed_layout.addWidget(QLabel("Speed:"))
        self.speed_slider = QSlider(Qt.Orientation.Horizontal)
        self.speed_slider.setMinimum(90)
        self.speed_slider.setMaximum(105)
        self.speed_slider.setValue(100)
        self.speed_slider.setTickPosition(QSlider.TickPosition.TicksBelow)
        self.speed_slider.setTickInterval(5)
        self.speed_slider.valueChanged.connect(self.update_speed_label)
        speed_layout.addWidget(self.speed_slider, 1)
        self.speed_label = QLabel("1.00x")
        self.speed_label.setMinimumWidth(60)
        speed_layout.addWidget(self.speed_label)
        voice_layout.addLayout(speed_layout)

        voice_group.setLayout(voice_layout)
        main_layout.addWidget(voice_group)

        output_group = QGroupBox("Output Settings")
        output_layout = QVBoxLayout()

        output_path_layout = QHBoxLayout()
        output_path_layout.addWidget(QLabel("Output Directory:"))
        self.output_path_input = QLineEdit()
        self.output_path_input.setReadOnly(True)
        output_path_layout.addWidget(self.output_path_input, 1)
        self.browse_btn = QPushButton("Browse")
        self.browse_btn.clicked.connect(self.browse_output_directory)
        output_path_layout.addWidget(self.browse_btn)
        output_layout.addLayout(output_path_layout)

        format_label = QLabel("Format: WAV (22050 Hz, 16-bit PCM, Mono)")
        format_label.setStyleSheet("color: #666;")
        output_layout.addWidget(format_label)

        output_group.setLayout(output_layout)
        main_layout.addWidget(output_group)

        generation_group = QGroupBox("Audio Generation")
        generation_layout = QVBoxLayout()

        self.generate_btn = QPushButton("Generate Audio")
        self.generate_btn.setMinimumHeight(50)
        self.generate_btn.setStyleSheet("""
            QPushButton {
                background-color: #4CAF50;
                color: white;
                font-size: 14px;
                font-weight: bold;
                border-radius: 5px;
            }
            QPushButton:hover {
                background-color: #45a049;
            }
            QPushButton:disabled {
                background-color: #cccccc;
            }
        """)
        self.generate_btn.clicked.connect(self.generate_audio)
        generation_layout.addWidget(self.generate_btn)

        self.cancel_btn = QPushButton("Cancel")
        self.cancel_btn.setEnabled(False)
        self.cancel_btn.clicked.connect(self.cancel_generation)
        generation_layout.addWidget(self.cancel_btn)

        self.progress_bar = QProgressBar()
        self.progress_bar.setMinimum(0)
        self.progress_bar.setMaximum(100)
        self.progress_bar.setValue(0)
        generation_layout.addWidget(self.progress_bar)

        self.status_label = QLabel("Ready")
        self.status_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        generation_layout.addWidget(self.status_label)

        generation_group.setLayout(generation_layout)
        main_layout.addWidget(generation_group)

        self.statusBar = QStatusBar()
        self.setStatusBar(self.statusBar)
        self.statusBar.showMessage("Ready")

        self.update_voice_info()

    def load_settings(self):
        output_dir = self.config_manager.get("output_directory")
        Path(output_dir).mkdir(parents=True, exist_ok=True)
        self.output_path_input.setText(output_dir)

        default_voice = self.config_manager.get("default_voice", "en_US-lessac-medium")
        model_names = self.voice_manager.get_model_names()
        name_mapping = self.voice_manager.get_model_name_mapping()
        
        for display_name, model_name in name_mapping.items():
            if model_name == default_voice:
                index = model_names.index(display_name)
                self.voice_combo.setCurrentIndex(index)
                break

        default_speed = self.config_manager.get("default_speed", 1.0)
        self.speed_slider.setValue(int(default_speed * 100))

    def update_char_count(self):
        text = self.text_input.toPlainText()
        char_count = len(text)
        self.char_count_label.setText(f"Characters: {char_count:,}")

    def update_voice_info(self):
        display_name = self.voice_combo.currentText()
        name_mapping = self.voice_manager.get_model_name_mapping()
        model_name = name_mapping.get(display_name, "")
        
        model = self.voice_manager.get_model_by_name(model_name)
        info_text = (
            f"<b>{model.display_name}</b><br>"
            f"Quality: {model.quality.title()} | "
            f"Gender: {model.gender.title()} | "
            f"Age: {model.age.title()}<br>"
            f"<i>{model.description}</i>"
        )
        self.voice_info_label.setText(info_text)

    def update_speed_label(self):
        speed = self.speed_slider.value() / 100.0
        self.speed_label.setText(f"{speed:.2f}x")

    def load_text_file(self):
        file_path, _ = QFileDialog.getOpenFileName(
            self,
            "Load Text File",
            "",
            "Text Files (*.txt);;All Files (*.*)"
        )
        
        if file_path:
            try:
                with open(file_path, 'r', encoding='utf-8') as f:
                    text = f.read()
                self.text_input.setPlainText(text)
                self.statusBar.showMessage(f"Loaded: {Path(file_path).name}")
            except Exception as e:
                QMessageBox.critical(self, "Error", f"Failed to load file: {str(e)}")

    def clear_text(self):
        self.text_input.clear()
        self.statusBar.showMessage("Text cleared")

    def browse_output_directory(self):
        directory = QFileDialog.getExistingDirectory(
            self,
            "Select Output Directory",
            self.output_path_input.text()
        )
        
        if directory:
            self.output_path_input.setText(directory)
            self.config_manager.set("output_directory", directory)
            self.config_manager.save_config()

    def generate_audio(self):
        text = self.text_input.toPlainText().strip()
        
        if not text:
            QMessageBox.warning(self, "Warning", "Please enter some text to generate audio.")
            return

        output_dir = self.output_path_input.text()
        if not output_dir:
            QMessageBox.warning(self, "Warning", "Please select an output directory.")
            return

        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        output_filename = f"piper_tts_{timestamp}.wav"
        output_path = os.path.join(output_dir, output_filename)

        display_name = self.voice_combo.currentText()
        name_mapping = self.voice_manager.get_model_name_mapping()
        model_name = name_mapping.get(display_name, "en_US-lessac-medium")
        
        speed = self.speed_slider.value() / 100.0

        self.audio_processor = AudioProcessor(
            model_name=model_name,
            speed=speed,
            max_workers=self.config_manager.get("thread_count", 4)
        )

        self.generation_thread = AudioGenerationThread(
            self.audio_processor,
            text,
            output_path
        )
        
        self.generation_thread.progress_updated.connect(self.update_progress)
        self.generation_thread.finished.connect(self.generation_finished)

        self.generate_btn.setEnabled(False)
        self.cancel_btn.setEnabled(True)
        self.voice_combo.setEnabled(False)
        self.speed_slider.setEnabled(False)
        self.load_file_btn.setEnabled(False)
        self.clear_btn.setEnabled(False)

        self.generation_thread.start()

    def update_progress(self, current: int, total: int, message: str):
        if total > 0:
            progress = int((current / total) * 100)
            self.progress_bar.setValue(progress)
        
        self.status_label.setText(message)
        self.statusBar.showMessage(message)

    def generation_finished(self, success: bool, message: str):
        self.generate_btn.setEnabled(True)
        self.cancel_btn.setEnabled(False)
        self.voice_combo.setEnabled(True)
        self.speed_slider.setEnabled(True)
        self.load_file_btn.setEnabled(True)
        self.clear_btn.setEnabled(True)

        if success:
            self.progress_bar.setValue(100)
            self.status_label.setText("Complete!")
            self.statusBar.showMessage(message)
            QMessageBox.information(self, "Success", message)
        else:
            self.progress_bar.setValue(0)
            self.status_label.setText("Failed")
            self.statusBar.showMessage(message)
            QMessageBox.critical(self, "Error", message)

    def cancel_generation(self):
        if self.audio_processor:
            self.audio_processor.cancel()
        
        self.status_label.setText("Cancelling...")
        self.statusBar.showMessage("Cancelling generation...")

    def closeEvent(self, event):
        if self.generation_thread and self.generation_thread.isRunning():
            reply = QMessageBox.question(
                self,
                "Confirm Exit",
                "Audio generation is in progress. Are you sure you want to exit?",
                QMessageBox.StandardButton.Yes | QMessageBox.StandardButton.No,
                QMessageBox.StandardButton.No
            )
            
            if reply == QMessageBox.StandardButton.Yes:
                if self.audio_processor:
                    self.audio_processor.cancel()
                self.generation_thread.wait(5000)
                event.accept()
            else:
                event.ignore()
        else:
            event.accept()
