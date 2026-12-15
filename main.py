import sys
from PyQt6.QtWidgets import QApplication, QWidget, QVBoxLayout, QLineEdit, QPushButton

app = QApplication(sys.argv)
window = QWidget()
window.setWindowTitle("farming and poulty")
window.resize(1000,600)
button = QPushButton("select your breed typy!", window)
button.clicked.connect(lambda:
                       button.setText("layer!"))
button.clicked.connect(lambda:
                       button.setText("broiler!"))
window.show()
sys.exit(app.exec())
