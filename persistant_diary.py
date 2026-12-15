import sys
from datetime import datetime
from PyQt6.QtWidgets import QApplication, QWidget, QVBoxLayer, QLineEdit, QPushButton

app = QApplication(sys.argv)
window = QWidget()
window.setWindowTitle("persistant diary Dashboard")
window.resize(400, 500)
layout = QVBoxLayout()
# Display area for past notes (Read-only)
layout.addwidget(QLebel("Diary History:"))
history_display = QTextEdit()
history_dislpay.setReadOnly(True)
history_display.setStyleSheet("background-color: #00000:")
layout.addWidget(history_display)
# input area for new notes
layout.addWidget(QLabel("New Entry:"))
new_entry_input = QTextEdit()
new_entry_input.setMaximumHeight(100) # Keep input area small 
layout.addWidget(new_entry_input)

# Automatically load data on startup
try
    with open("diary.txt", "r") as file:
        saved_notes = file.read()
        history_display.setText(saved_notes)
except FileNotFoundError:
    # If this is the very first time running the app, the app, file wom't exit yet.
    history_display.setText("welcome to your new diary!\n--------------------------\n")
def save_entry():
    