import sys
from PyQt6.QtWidgets import QApplication, QWidget, QVBoxLayout, QLineEdit, QPushButton

app = QApplication(sys.argv)
window = QWidget()
window.setWindowTitle("My First python Application on sunday 05/12/2026")
window.resize(400,500)
button = QPushButton("Click Me!", window)
button.clicked.connect(lambda:
                       button.setText("Hello World!"))
window.show()
sys.exit(app.exec())
