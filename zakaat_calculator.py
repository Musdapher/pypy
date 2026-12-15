import sys
from PyQt6.QtCore import Qt
from PyQt6.QtGui import QDoubleValidator
from PyQt6.QtWidgets import (
    QApplication,
    QComboBox,
    QFormLayout,
    QGroupBox,
    QHBoxLayout,
    QLabel,
    QLineEdit,
    QMessageBox,
    QPushButton,
    QVBoxLayout,
    QWidget,
)

ZAKAAT_RATE = 0.025  # 2.5%

CURRENCY_SYMBOLS = {
    "USD ($)": "$",
    "NGN (₦)": "₦",
    "EUR (€)": "€",
    "GBP (£)": "£",
    "SAR (﷼)": "﷼",
}


class ZakaatCalculator(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Zakaat Calculator")
        self.setMinimumWidth(460)
        self.resize(480, 620)
        self._init_ui()

    def _make_numeric_input(self, placeholder: str = "0.00") -> QLineEdit:
        field = QLineEdit()
        field.setPlaceholderText(placeholder)
        validator = QDoubleValidator(0.0, 1e15, 2, self)
        validator.setNotation(QDoubleValidator.Notation.StandardNotation)
        field.setValidator(validator)
        return field

    def _init_ui(self) -> None:
        root_layout = QVBoxLayout(self)
        root_layout.setSpacing(12)

        # Header & Currency
        top_bar = QHBoxLayout()
        title = QLabel("Zakaat Calculator")
        title.setStyleSheet("font-size: 18px; font-weight: bold;")
        top_bar.addWidget(title)
        top_bar.addStretch()

        top_bar.addWidget(QLabel("Currency:"))
        self.currency_combo = QComboBox()
        self.currency_combo.addItems(CURRENCY_SYMBOLS.keys())
        self.currency_combo.currentTextChanged.connect(self._on_currency_changed)
        top_bar.addWidget(self.currency_combo)
        root_layout.addLayout(top_bar)

        # Nisab Settings Group
        nisab_group = QGroupBox("Nisab Threshold Settings")
        nisab_layout = QFormLayout(nisab_group)

        self.nisab_standard_combo = QComboBox()
        self.nisab_standard_combo.addItems([
            "Silver Standard (595g equivalent)",
            "Gold Standard (85g equivalent)",
            "Custom Nisab Value",
        ])
        self.nisab_standard_combo.currentIndexChanged.connect(self._on_nisab_mode_changed)
        nisab_layout.addRow("Nisab Basis:", self.nisab_standard_combo)

        self.nisab_input = self._make_numeric_input("Enter Nisab threshold")
        self.nisab_input.setText("650.00")  # Default sample value; adjust to current market rate
        nisab_layout.addRow("Nisab Value:", self.nisab_input)

        root_layout.addWidget(nisab_group)

        # Assets & Liabilities Group
        assets_group = QGroupBox("Assets & Liabilities")
        assets_layout = QFormLayout(assets_group)

        self.savings_input = self._make_numeric_input("Cash in hand & bank accounts")
        self.gold_input = self._make_numeric_input("Market value of gold")
        self.silver_input = self._make_numeric_input("Market value of silver")
        self.investments_input = self._make_numeric_input("Stocks, shares, crypto, business stock")
        self.receivables_input = self._make_numeric_input("Money owed to you (expected back)")
        self.debts_input = self._make_numeric_input("Short-term debts & immediate liabilities")

        assets_layout.addRow("Cash & Savings:", self.savings_input)
        assets_layout.addRow("Gold Value:", self.gold_input)
        assets_layout.addRow("Silver Value:", self.silver_input)
        assets_layout.addRow("Investments / Stock:", self.investments_input)
        assets_layout.addRow("Receivables:", self.receivables_input)
        assets_layout.addRow("Debts / Liabilities:", self.debts_input)

        root_layout.addWidget(assets_group)

        # Action Buttons
        btn_row = QHBoxLayout()
        self.calc_btn = QPushButton("Calculate Zakaat")
        self.calc_btn.setMinimumHeight(38)
        self.calc_btn.setStyleSheet("font-weight: bold;")
        self.calc_btn.clicked.connect(self.calculate_zakaat)

        self.clear_btn = QPushButton("Clear All")
        self.clear_btn.setMinimumHeight(38)
        self.clear_btn.clicked.connect(self.clear_fields)

        btn_row.addWidget(self.calc_btn)
        btn_row.addWidget(self.clear_btn)
        root_layout.addLayout(btn_row)

        # Results Breakdown Group
        result_group = QGroupBox("Summary & Zakaat Due")
        result_layout = QVBoxLayout(result_group)

        self.breakdown_label = QLabel(
            "Total Assets: $0.00\n"
            "Less Liabilities: $0.00\n"
            "Net Zakatable Wealth: $0.00\n"
            "Nisab Threshold: $650.00\n"
            "Nisab Status: Below Nisab"
        )
        self.breakdown_label.setTextInteractionFlags(Qt.TextInteractionFlag.TextSelectableByMouse)
        result_layout.addWidget(self.breakdown_label)

        self.zakaat_due_label = QLabel("Zakaat Due (2.5%): $0.00")
        self.zakaat_due_label.setStyleSheet("font-size: 16px; font-weight: bold; padding-top: 6px;")
        self.zakaat_due_label.setTextInteractionFlags(Qt.TextInteractionFlag.TextSelectableByMouse)
        result_layout.addWidget(self.zakaat_due_label)

        root_layout.addWidget(result_group)

        note = QLabel(
            "Note: Update the Nisab value to match current local gold or silver market prices "
            "and confirm eligibility (such as holding wealth above Nisab for one lunar year)."
        )
        note.setWordWrap(True)
        note.setStyleSheet("color: gray; font-size: 11px;")
        root_layout.addWidget(note)

    def _symbol(self) -> str:
        return CURRENCY_SYMBOLS.get(self.currency_combo.currentText(), "$")

    def _parse_amount(self, field: QLineEdit, label: str) -> float:
        text = field.text().strip().replace(",", "")
        if not text:
            return 0.0
        try:
            value = float(text)
        except ValueError as exc:
            raise ValueError(f"Invalid number in '{label}'.") from exc
        if value < 0:
            raise ValueError(f"'{label}' cannot be negative.")
        return value

    def _on_nisab_mode_changed(self, index: int) -> None:
        self.nisab_input.setReadOnly(False)
        if index == 2:  # Custom
            self.nisab_input.setFocus()

    def _on_currency_changed(self, _currency: str) -> None:
        self.calculate_zakaat(show_errors=False)

    def calculate_zakaat(self, show_errors: bool = True) -> None:
        try:
            nisab = self._parse_amount(self.nisab_input, "Nisab Value")
            savings = self._parse_amount(self.savings_input, "Cash & Savings")
            gold = self._parse_amount(self.gold_input, "Gold Value")
            silver = self._parse_amount(self.silver_input, "Silver Value")
            investments = self._parse_amount(self.investments_input, "Investments / Stock")
            receivables = self._parse_amount(self.receivables_input, "Receivables")
            debts = self._parse_amount(self.debts_input, "Debts / Liabilities")
        except ValueError as err:
            if show_errors:
                QMessageBox.warning(self, "Input Error", str(err))
            return

        sym = self._symbol()
        total_assets = savings + gold + silver + investments + receivables
        net_wealth = max(0.0, total_assets - debts)
        meets_nisab = net_wealth >= nisab and nisab > 0
        zakaat_due = net_wealth * ZAKAAT_RATE if meets_nisab else 0.0

        status_text = "Meets Nisab (Zakaat Obligatory)" if meets_nisab else "Below Nisab (No Zakaat Due)"

        self.breakdown_label.setText(
            f"Total Assets: {sym}{total_assets:,.2f}\n"
            f"Less Liabilities: {sym}{debts:,.2f}\n"
            f"Net Zakatable Wealth: {sym}{net_wealth:,.2f}\n"
            f"Nisab Threshold: {sym}{nisab:,.2f}\n"
            f"Nisab Status: {status_text}"
        )
        self.zakaat_due_label.setText(f"Zakaat Due (2.5%): {sym}{zakaat_due:,.2f}")

    def clear_fields(self) -> None:
        for field in (
            self.savings_input,
            self.gold_input,
            self.silver_input,
            self.investments_input,
            self.receivables_input,
            self.debts_input,
        ):
            field.clear()
        self.calculate_zakaat(show_errors=False)


def main() -> None:
    app = QApplication(sys.argv)
    window = ZakaatCalculator()
    window.show()
    sys.exit(app.exec())


if __name__ == "__main__":
    main()