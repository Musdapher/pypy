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
def naira(amount):
    """Format a number as naira, e.g. ₦1,250.00"""
    return f"₦{amount:,.2f}"


class CanteenApp(QWidget):
    def __init__(self):
        super().__init__()
        self.setObjectName("root")
        self.setWindowTitle("School Canteen Checkout")
        self.resize(560, 780)
        self.setStyleSheet(STYLE)

        # List of order items; each item is a dict: name, price, qty
        self.order = []
        self.order_closed = False  # True after a successful checkout

        self.build_ui()
        self.refresh_summary()
        self.set_status("Welcome! Select a product to begin.", "info")

    # ---------- UI ----------
    def build_ui(self):
        outer = QVBoxLayout(self)
        outer.setContentsMargins(20, 18, 20, 20)
        outer.setSpacing(10)

        banner = QLabel("🍽️ School Canteen Checkout")
        banner.setObjectName("banner")
        banner.setAlignment(Qt.AlignmentFlag.AlignCenter)
        outer.addWidget(banner)

        tagline = QLabel("Fast, friendly and accurate billing")
        tagline.setObjectName("tagline")
        tagline.setAlignment(Qt.AlignmentFlag.AlignCenter)
        outer.addWidget(tagline)

        card = QFrame()
        card.setObjectName("card")
        outer.addWidget(card)

        layout = QGridLayout(card)
        layout.setContentsMargins(20, 20, 20, 20)
        layout.setHorizontalSpacing(12)
        layout.setVerticalSpacing(12)
        layout.setColumnStretch(1, 1)

        section1 = QLabel("1. Choose items")
        section1.setObjectName("section")
        layout.addWidget(section1, 0, 0, 1, 2)

        layout.addWidget(QLabel("Product:"), 1, 0)
        self.product_box = QComboBox()
        for name, price in PRODUCTS.items():
            self.product_box.addItem(f"{name} - {naira(price)}", name)
        layout.addWidget(self.product_box, 1, 1)

        layout.addWidget(QLabel("Quantity:"), 2, 0)
        self.qty_input = QLineEdit("1")
        self.qty_input.setPlaceholderText("Enter quantity")
        layout.addWidget(self.qty_input, 2, 1)

        self.add_btn = QPushButton("➕  Add to Order")
        self.add_btn.setObjectName("add")
        self.add_btn.setCursor(Qt.CursorShape.PointingHandCursor)
        self.add_btn.clicked.connect(self.add_to_order)
        layout.addWidget(self.add_btn, 3, 0, 1, 2)

        section2 = QLabel("2. Order summary / receipt")
        section2.setObjectName("section")
        layout.addWidget(section2, 4, 0, 1, 2)

        self.summary = QTextEdit()
        self.summary.setReadOnly(True)
        self.summary.setFont(QFont("Courier New", 10))
        layout.addWidget(self.summary, 5, 0, 1, 2)

        self.status = QLabel("")
        self.status.setObjectName("status")
        self.status.setWordWrap(True)
        layout.addWidget(self.status, 6, 0, 1, 2)

        section3 = QLabel("3. Payment")
        section3.setObjectName("section")
        layout.addWidget(section3, 7, 0, 1, 2)

        layout.addWidget(QLabel("Amount Paid (₦):"), 8, 0)
        self.paid_input = QLineEdit()
        self.paid_input.setPlaceholderText("Enter amount paid")
        layout.addWidget(self.paid_input, 8, 1)

        self.checkout_btn = QPushButton("💳  Checkout")
        self.checkout_btn.setObjectName("checkout")
        self.checkout_btn.setCursor(Qt.CursorShape.PointingHandCursor)
        self.checkout_btn.clicked.connect(self.checkout)
        layout.addWidget(self.checkout_btn, 9, 0, 1, 2)

        self.new_btn = QPushButton("🔄  New Order")
        self.new_btn.setObjectName("new")
        self.new_btn.setCursor(Qt.CursorShape.PointingHandCursor)
        self.new_btn.clicked.connect(self.new_order)
        layout.addWidget(self.new_btn, 10, 0, 1, 2)

    # ---------- Helpers ----------
    def set_status(self, message, kind="info"):
        colors = {
            "info":    ("#ede9fe", "#5b21b6"),
            "success": ("#d1fae5", "#065f46"),
            "warning": ("#fef3c7", "#92400e"),
            "error":   ("#fee2e2", "#991b1b"),
        }
        bg, fg = colors[kind]
        self.status.setStyleSheet(f"background-color: {bg}; color: {fg};")
        self.status.setText(message)

    def show_error(self, message):
        self.set_status(message, "error")
        QMessageBox.warning(self, "Error", message)

    def calculate_subtotal(self):
        """Loop through the order, return the subtotal."""
        subtotal = 0
        for item in self.order:
            subtotal += item["price"] * item["qty"]
        return subtotal

    def get_discount_rate(self, subtotal):
        if subtotal < 2000:
            return 0.0
        elif subtotal < 5000:
            return 0.05
        else:
            return 0.10

    def item_lines(self):
        """Build the receipt lines for each item using a for loop."""
        lines = []
        for item in self.order:
            cost = item["price"] * item["qty"]
            lines.append(
                f"{item['name']}\n"
                f"   {item['qty']} x {naira(item['price'])} = {naira(cost)}"
            )
        return lines

    def refresh_summary(self):
        lines = ["=== CANTEEN RECEIPT ===", ""]
        if self.order:
            lines.extend(self.item_lines())
        else:
            lines.append("(no items yet)")
        lines.append("")
        lines.append(f"Subtotal: {naira(self.calculate_subtotal())}")
        self.summary.setPlainText("\n".join(lines))

 # ---------- Actions ----------
    def add_to_order(self):
        if self.order_closed:
            self.show_error("This order is complete. Click 'New Order' to continue.")
            return

        try:
            qty = int(self.qty_input.text().strip())
        except ValueError:
            self.show_error("Quantity must be a whole number (e.g. 1, 2, 3).")
            return

        if qty <= 0:
            self.show_error("Quantity must be greater than zero.")
            return

        name = self.product_box.currentData()
        price = PRODUCTS[name]

        # If the product is already in the order, increase its quantity
        for item in self.order:
            if item["name"] == name:
                item["qty"] += qty
                break
        else:
            self.order.append({"name": name, "price": price, "qty": qty})

        self.qty_input.setText("1")
        self.refresh_summary()
        self.set_status(f"Added {qty} x {name}.", "success")

    def checkout(self):
        if self.order_closed:
            self.show_error("This order is already paid. Click 'New Order'.")
            return

        if not self.order:
            self.show_error("The order is empty. Add at least one item first.")
            return

        try:
            paid = float(self.paid_input.text().strip().replace(",", ""))
        except ValueError:
            self.show_error("Amount paid must be a valid number.")
            return

        if paid < 0:
            self.show_error("Amount paid cannot be negative.")
            return

        subtotal = self.calculate_subtotal()
        rate = self.get_discount_rate(subtotal)
        discount = subtotal * rate
        total = subtotal - discount

  # Build the receipt
        lines = ["=== CANTEEN RECEIPT ===", ""]
        lines.extend(self.item_lines())
        lines.append("")
        lines.append(f"Subtotal:     {naira(subtotal)}")
        lines.append(f"Discount ({rate * 100:.0f}%): -{naira(discount)}")
        lines.append(f"Final Total:  {naira(total)}")
        lines.append(f"Amount Paid:  {naira(paid)}")

        if paid < total:
            # Not enough: show shortfall, keep the order open
            shortfall = total - paid
            lines.append("")
            lines.append(f"Balance Due:  {naira(shortfall)}")
            self.summary.setPlainText("\n".join(lines))
            self.set_status(
                f"Insufficient payment. Customer must pay {naira(shortfall)} more.",
                "warning",
            )
            return

        change = paid - total
        lines.append(f"Change Due:   {naira(change)}")
        lines.append("")
        lines.append("Thank you for your purchase!")
        self.summary.setPlainText("\n".join(lines))
        self.order_closed = True
        self.set_status(
            f"Payment complete. Give change: {naira(change)}. Click 'New Order' next.",
            "success",
        )

    def new_order(self):
        self.order.clear()
        self.order_closed = False
        self.qty_input.setText("1")
        self.paid_input.clear()
        self.product_box.setCurrentIndex(0)
        self.refresh_summary()
        self.set_status("New order started. Select a product to begin.", "info")


if __name__ == "__main__":
    app = QApplication(sys.argv)
    app.setStyle("Fusion")
    window = CanteenApp()
    window.show()
    sys.exit(app.exec())
