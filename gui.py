import sys
import winsound
import time
import threading
from PyQt6.QtWidgets import (QApplication, QMainWindow, QWidget, QVBoxLayout, 
                             QHBoxLayout, QLabel, QTextEdit, QPushButton, 
                             QMessageBox, QScrollArea, QFrame)
from PyQt6.QtCore import Qt, pyqtSignal, QObject
from PyQt6.QtGui import QFont, QCursor


try:
    from morse_logic import MorseAutomaton
except ImportError:
    class MorseAutomaton:
        def decode_char(self, char): return "A", "Log: Decoded A"
        def encode_text(self, text): return ".-"

class AudioWorker(QObject):
    status_update = pyqtSignal(str)
    finished = pyqtSignal()

    def __init__(self, morse_code):
        super().__init__()
        self.morse_code = morse_code

    def run(self):
        self.status_update.emit("🔊 Playing Audio...")
        for symbol in self.morse_code:
            if symbol == '.':
                winsound.Beep(700, 200)
            elif symbol == '-':
                winsound.Beep(700, 600)
            elif symbol == ' ':
                time.sleep(1.0) 
            elif symbol == '/':
                time.sleep(2.0)
        self.status_update.emit("✔ Audio Finished")
        time.sleep(1.5)
        self.status_update.emit("Ready")
        self.finished.emit()


class MorseApp(QMainWindow):
    def __init__(self):
        super().__init__()
        self.automaton = MorseAutomaton()
        self.initUI()
        self.center_and_size_window()

    def center_and_size_window(self):
        """Sizes the window appropriately and centers it on the active screen."""
        self.resize(600, 650)
        self.setMinimumSize(500, 500)
        
        screen_geometry = self.screen().availableGeometry()
        window_geometry = self.frameGeometry()
        
        center_point = screen_geometry.center()
        
        window_geometry.moveCenter(center_point)
        self.move(window_geometry.topLeft())

    def initUI(self):
        self.setWindowTitle(" Morse Code Translator")

        self.setStyleSheet("""
            * { color: #2C3E50; } 
            
            /* Explicitly set backgrounds so system theme doesn't bleed through */
            QMainWindow, QWidget#MainWidget { background-color: #FDFBF7; } 
            QScrollArea { background-color: transparent; border: none; }
            
            QLabel#Title { font-size: 22px; font-weight: bold; color: #34495E; }
            QLabel#Subtitle { font-size: 12px; color: #7F8C8D; margin-bottom: 5px; }
            QLabel#SectionHeader { font-size: 11px; font-weight: bold; color: #95A5A6; text-transform: uppercase; }
            
            QTextEdit {
                background-color: #FFFFFF;
                border: 2px solid #EAECEE;
                border-radius: 8px;
                padding: 10px;
                font-family: 'Consolas', 'Courier New', monospace;
                font-size: 13px;
                color: #2C3E50;
            }
            QTextEdit:focus { border: 2px solid #AEC6CF; } /* Pastel blue focus ring */
            
            /* Distinct but soft styling for logs */
            QTextEdit#Logs { background-color: #F8F9F9; color: #5D6D7E; font-size: 12px; }
            
            QPushButton {
                font-family: 'Segoe UI', sans-serif;
                font-size: 12px; font-weight: bold;
                color: #2C3E50; border-radius: 6px; padding: 8px 16px; border: none;
            }
            
            /* Pastel Color Palette */
            QPushButton#BtnTranslateEng { background-color: #AEC6CF; } /* Pastel Blue */
            QPushButton#BtnTranslateEng:hover { background-color: #9DB4BD; }
            
            QPushButton#BtnTranslateMorse { background-color: #C3B1E1; } /* Pastel Purple */
            QPushButton#BtnTranslateMorse:hover { background-color: #B1A0CD; }
            
            QPushButton#BtnClear { background-color: #FFB7B2; } /* Pastel Red */
            QPushButton#BtnClear:hover { background-color: #E6A5A0; }
            
            QPushButton#BtnAudio { background-color: #B5EAD7; font-size: 13px; padding: 10px; } /* Pastel Green */
            QPushButton#BtnAudio:hover { background-color: #A3D3C1; }
            
            QPushButton#BtnCopy { background-color: transparent; color: #7F8C8D; }
            QPushButton#BtnCopy:hover { color: #2C3E50; background-color: #EAECEE; }
            
            QStatusBar { background-color: #F2F3F4; color: #7F8C8D; }
        """)

        scroll_area = QScrollArea()
        scroll_area.setWidgetResizable(True)
        
        main_widget = QWidget()
        main_widget.setObjectName("MainWidget") 
        layout = QVBoxLayout(main_widget)
        layout.setContentsMargins(30, 20, 30, 20)
        layout.setSpacing(12)

        # 1. HEADER
        title = QLabel("Morse Code Translator")
        title.setObjectName("Title")
        layout.addWidget(title)

        # 2. INPUT SECTION
        input_label = QLabel("Input (Text or Morse)")
        input_label.setObjectName("SectionHeader")
        layout.addWidget(input_label)

        self.input_text = QTextEdit()
        self.input_text.setPlaceholderText("Type your text or .- morse code here...")
        self.input_text.setFixedHeight(80)
        layout.addWidget(self.input_text)

        # 3. BUTTONS
        btn_layout = QHBoxLayout()
        
        self.btn_clear = QPushButton("✖ Clear All")
        self.btn_clear.setObjectName("BtnClear")
        self.btn_clear.setCursor(QCursor(Qt.CursorShape.PointingHandCursor))
        self.btn_clear.clicked.connect(self.on_clear)
        
        self.btn_to_eng = QPushButton("↓ Translate to English")
        self.btn_to_eng.setObjectName("BtnTranslateEng")
        self.btn_to_eng.setCursor(QCursor(Qt.CursorShape.PointingHandCursor))
        self.btn_to_eng.clicked.connect(self.on_to_english)
        
        self.btn_to_morse = QPushButton("↓ Translate to Morse")
        self.btn_to_morse.setObjectName("BtnTranslateMorse")
        self.btn_to_morse.setCursor(QCursor(Qt.CursorShape.PointingHandCursor))
        self.btn_to_morse.clicked.connect(self.on_to_morse)

        btn_layout.addWidget(self.btn_clear)
        btn_layout.addStretch() 
        btn_layout.addWidget(self.btn_to_eng)
        btn_layout.addWidget(self.btn_to_morse)
        layout.addLayout(btn_layout)

        # 4. OUTPUT SECTION
        out_header_layout = QHBoxLayout()
        output_label = QLabel("Translation Result")
        output_label.setObjectName("SectionHeader")
        
        self.btn_copy = QPushButton("📋 Copy Result")
        self.btn_copy.setObjectName("BtnCopy")
        self.btn_copy.setCursor(QCursor(Qt.CursorShape.PointingHandCursor))
        self.btn_copy.clicked.connect(self.on_copy)
        
        out_header_layout.addWidget(output_label)
        out_header_layout.addStretch()
        out_header_layout.addWidget(self.btn_copy)
        layout.addLayout(out_header_layout)

        self.output_text = QTextEdit()
        self.output_text.setReadOnly(True)
        self.output_text.setFixedHeight(80)
        layout.addWidget(self.output_text)

        # AUDIO BUTTON
        self.btn_audio = QPushButton("🔊 Play Output Audio")
        self.btn_audio.setObjectName("BtnAudio")
        self.btn_audio.setCursor(QCursor(Qt.CursorShape.PointingHandCursor))
        self.btn_audio.clicked.connect(self.on_play_sound)
        layout.addWidget(self.btn_audio)

        # 5. LOGS SECTION
        logs_label = QLabel("Visual State Tracker")
        logs_label.setObjectName("SectionHeader")
        layout.addWidget(logs_label)

        self.log_text = QTextEdit()
        self.log_text.setObjectName("Logs")
        self.log_text.setReadOnly(True)
        self.log_text.setMinimumHeight(80)
        layout.addWidget(self.log_text)

        scroll_area.setWidget(main_widget)
        self.setCentralWidget(scroll_area)

        self.statusBar().showMessage("Ready")

    # --- LOGIC HANDLERS ---
    def set_status(self, message):
        self.statusBar().showMessage(message)

    def on_to_english(self):
        raw_input = self.input_text.toPlainText().strip()
        if not raw_input:
            QMessageBox.warning(self, "Warning", "Please enter Morse Code first.")
            return

        self.set_status("Translating to English...")
        words = raw_input.split('/')
        translated_sentence = []
        all_logs = ""

        try:
            for word in words:
                letters = word.strip().split(' ')
                translated_word = ""
                for morse_char in letters:
                    if not morse_char: continue
                    decoded, log_str = self.automaton.decode_char(morse_char)
                    translated_word += decoded
                    all_logs += log_str + "\n\n"
                translated_sentence.append(translated_word)
            
            self.output_text.setPlainText(" ".join(translated_sentence))
            self.log_text.setPlainText(all_logs.strip())
            self.set_status("✔ Translation Complete")
        except Exception as e:
            QMessageBox.critical(self, "Error", f"Error: {e}")
            self.set_status("❌ Error Occurred")

    def on_to_morse(self):
        text_input = self.input_text.toPlainText().strip()
        if not text_input:
            QMessageBox.warning(self, "Warning", "Please enter Text first.")
            return

        self.set_status("Translating to Morse...")
        try:
            morse_result = self.automaton.encode_text(text_input)
            self.output_text.setPlainText(morse_result)
            
            all_logs = "--- AUTOMATA VERIFICATION OF OUTPUT ---\n\n"
            words = morse_result.split('/')
            for word in words:
                letters = word.strip().split(' ')
                for morse_char in letters:
                    if not morse_char or morse_char == "?": continue
                    _, log_str = self.automaton.decode_char(morse_char)
                    all_logs += log_str + "\n\n"
            
            self.log_text.setPlainText(all_logs.strip())
            self.set_status("✔ Translation Complete")
        except Exception as e:
            QMessageBox.critical(self, "Error", f"Error: {e}")
            self.set_status("❌ Error Occurred")

    def on_copy(self):
        content = self.output_text.toPlainText().strip()
        if content:
            QApplication.clipboard().setText(content)
            self.set_status("✔ Copied to Clipboard")

    def on_clear(self):
        self.input_text.clear()
        self.output_text.clear()
        self.log_text.clear()
        self.set_status("Cleared all fields")

    def on_play_sound(self):
        content = self.output_text.toPlainText().strip()
        if set(content).issubset({'.', '-', ' ', '/'}):
            self.btn_audio.setEnabled(False)
            self.thread = threading.Thread(target=self.run_audio_worker, args=(content,))
            self.thread.start()
        else:
            QMessageBox.information(self, "Info", "Output must be Morse Code to play sound.")

    def run_audio_worker(self, content):
        self.worker = AudioWorker(content)
        self.worker.status_update.connect(self.set_status)
        self.worker.finished.connect(lambda: self.btn_audio.setEnabled(True))
        self.worker.run()

if __name__ == '__main__':
    QApplication.setHighDpiScaleFactorRoundingPolicy(Qt.HighDpiScaleFactorRoundingPolicy.PassThrough)
    app = QApplication(sys.argv)
    
    font = QFont("Segoe UI", 10)
    app.setFont(font)
    
    window = MorseApp()
    window.show()
    sys.exit(app.exec())