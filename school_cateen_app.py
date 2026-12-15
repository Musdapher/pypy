import sys

from PyQt6.QtCore import Qt
from PyQt6.QtGui import QFont
from PyQt6.QtWidgets import (
    QApplication, QComboBox, QFrame, QGridLayout, QLabel, QLineEdit,
    QMessageBox, QPushButton, QTextEdit, QVBoxLayout, QWidget,
)

# Dictionary of products and their prices (naira)
PRODUCTS = {
    "Meat Pie": 700,
    "Sausage Roll": 500,
    "Bottled Water": 200,
    "Soft Drink": 350,
    "Jollof Rice": 2000,
    "Chicken & Chips": 2500,
    "Fruit Juice": 600,
}