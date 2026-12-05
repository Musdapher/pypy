import sys
from PyQt6.QtWidgets import QApplication, QWidget, QVBoxLayout, QLineEdit, QPushButton

app = QApplication(sys.argv)
window = QWidget()
window.setWindowTitle("My First python App")
window.resize(400,500)
button = QPushButton("Click Me!", window)
button.clicked.connect(lambda:
                       button.setText("Hello World!"))
window.show()
sys.exit(app.exec())
