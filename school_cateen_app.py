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

STYLE = """
QWidget#root {
    background: qlineargradient(x1:0, y1:0, x2:1, y2:1,
                stop:0 #4f46e5, stop:0.55 #7c3aed, stop:1 #ec4899);
}
QLabel#banner {
    color: white;
    font-size: 24px;
    font-weight: bold;
    padding: 6px;
}
QLabel#tagline {
    color: #e9d5ff;
    font-size: 12px;
}
QFrame#card {
    background-color: #ffffff;
    border-radius: 16px;
}
QLabel {
    color: #374151;
    font-size: 13px;
    font-weight: 600;
}
QLabel#section {
    color: #4f46e5;
    font-size: 14px;
    font-weight: bold;
}
QComboBox, QLineEdit {
    background-color: #f5f3ff;
    border: 2px solid #ddd6fe;
    border-radius: 8px;
    padding: 7px 10px;
    font-size: 13px;
    color: #1f2937;
}
QComboBox:focus, QLineEdit:focus {
    border: 2px solid #7c3aed;
    background-color: #ffffff;
}
QComboBox QAbstractItemView {
    background: white;
    color: #1f2937;
    selection-background-color: #7c3aed;
    selection-color: white;
}
QTextEdit {
    background-color: #fffdf5;
    border: 2px dashed #c4b5fd;
    border-radius: 10px;
    padding: 8px;
    color: #1f2937;
}
QPushButton {
    border: none;
    border-radius: 10px;
    padding: 11px;
    font-size: 14px;
    font-weight: bold;
    color: white;
}
QPushButton#add      { background-color: #10b981; }
QPushButton#add:hover      { background-color: #059669; }
QPushButton#checkout { background-color: #f59e0b; }
QPushButton#checkout:hover { background-color: #d97706; }
QPushButton#new      { background-color: #3b82f6; }
QPushButton#new:hover      { background-color: #2563eb; }
QPushButton:pressed { padding-top: 13px; }
QLabel#status {
    border-radius: 8px;
    padding: 8px;
    font-size: 13px;
    font-weight: bold;
}
"""
