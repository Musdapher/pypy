import random
import sys
from PyQt6.QtCore import Qt
from PyQt6.QtGui import QIntValidator
from PyQt6.QtWidgets import (
    QApplication,
    QComboBox,
    QFrame,
    QHBoxLayout,
    QLabel,
    QLineEdit,
    QPushButton,
    QVBoxLayout,
    QWidget,
)

DIFFICULTY_CONFIG = {
    "Easy (1–50, 7 tries)": {"min_val": 1, "max_val": 50, "attempts": 7, "base_points": 150},
    "Normal (1–100, 6 tries)": {"min_val": 1, "max_val": 100, "attempts": 6, "base_points": 250},
    "Hard (1–250, 7 tries)": {"min_val": 1, "max_val": 250, "attempts": 7, "base_points": 500},
}


class GuessTheNumberGame(QWidget):
    def __init__(self) -> None:
        super().__init__()
        self.setWindowTitle("Guess the Number — Arcade Edition")
        self.setMinimumWidth(450)
        self.resize(470, 560)

        self.min_val = 1
        self.max_val = 100
        self.max_attempts = 6
        self.attempts_remaining = 6
        self.secret_number = 0
        self.score = 0
        self.best_score = 0
        self.guesses: list[int] = []

        self._build_ui()
        self._apply_theme()
        self.start_new_round()

    def _build_ui(self) -> None:
        root = QVBoxLayout(self)
        root.setContentsMargins(20, 20, 20, 20)
        root.setSpacing(14)

        # Top Title & Best Score
        header_row = QHBoxLayout()
        title = QLabel("Guess the Number")
        title.setObjectName("titleLabel")
        header_row.addWidget(title)
        header_row.addStretch()

        self.best_label = QLabel("Best: 0")
        self.best_label.setObjectName("badgeLabel")
        header_row.addWidget(self.best_label)
        root.addLayout(header_row)

        # Difficulty Selector
        diff_row = QHBoxLayout()
        diff_label = QLabel("Difficulty:")
        diff_label.setObjectName("mutedLabel")
        self.difficulty_combo = QComboBox()
        self.difficulty_combo.addItems(DIFFICULTY_CONFIG.keys())
        self.difficulty_combo.setCurrentIndex(1)
        self.difficulty_combo.currentTextChanged.connect(self.start_new_round)
        diff_row.addWidget(diff_label)
        diff_row.addWidget(self.difficulty_combo, stretch=1)
        root.addLayout(diff_row)

        # Main Game Card
        self.card = QFrame()
        self.card.setObjectName("gameCard")
        card_layout = QVBoxLayout(self.card)
        card_layout.setContentsMargins(18, 18, 18, 18)
        card_layout.setSpacing(10)

        self.instruction_label = QLabel("Guess a number between 1 and 100:")
        self.instruction_label.setObjectName("instructionLabel")
        self.instruction_label.setWordWrap(True)
        card_layout.addWidget(self.instruction_label)

        # Input + Submit
        input_row = QHBoxLayout()
        self.guess_entry = QLineEdit()
        self.guess_entry.setPlaceholderText("Type your guess...")
        self.guess_entry.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.guess_entry.setMinimumHeight(42)
        self.guess_validator = QIntValidator(1, 100, self)
        self.guess_entry.setValidator(self.guess_validator)
        self.guess_entry.returnPressed.connect(self.check_guess)

        self.guess_btn = QPushButton("Submit Guess")
        self.guess_btn.setObjectName("primaryBtn")
        self.guess_btn.setMinimumHeight(42)
        self.guess_btn.clicked.connect(self.check_guess)

        input_row.addWidget(self.guess_entry, stretch=1)
        input_row.addWidget(self.guess_btn)
        card_layout.addLayout(input_row)

        # Status & Feedback
        self.attempts_label = QLabel("Attempts remaining: 6")
        self.attempts_label.setObjectName("statsLabel")
        card_layout.addWidget(self.attempts_label)

        self.feedback_label = QLabel("Make your first guess to start!")
        self.feedback_label.setObjectName("feedbackNeutral")
        self.feedback_label.setWordWrap(True)
        card_layout.addWidget(self.feedback_label)

        self.hint_label = QLabel("Proximity clue: waiting...")
        self.hint_label.setObjectName("hintLabel")
        card_layout.addWidget(self.hint_label)

        root.addWidget(self.card)

        # History Panel
        history_card = QFrame()
        history_card.setObjectName("subCard")
        history_layout = QVBoxLayout(history_card)
        history_layout.setContentsMargins(14, 12, 14, 12)
        history_layout.setSpacing(6)

        history_title = QLabel("Guess History")
        history_title.setObjectName("sectionTitle")
        history_layout.addWidget(history_title)

        self.history_label = QLabel("No guesses yet.")
        self.history_label.setObjectName("mutedLabel")
        self.history_label.setWordWrap(True)
        history_layout.addWidget(self.history_label)

        root.addWidget(history_card)

        # Footer Controls & Score
        footer_row = QHBoxLayout()
        self.score_label = QLabel("Score: 0")
        self.score_label.setObjectName("statsLabel")
        footer_row.addWidget(self.score_label)
        footer_row.addStretch()

        self.new_round_btn = QPushButton("New Round")
        self.new_round_btn.setObjectName("secondaryBtn")
        self.new_round_btn.setMinimumHeight(36)
        self.new_round_btn.clicked.connect(self.start_new_round)
        footer_row.addWidget(self.new_round_btn)

        root.addLayout(footer_row)

    def _apply_theme(self) -> None:
        self.setStyleSheet("""
            QWidget {
                background-color: #111622;
                color: #e6edf7;
                font-family: "Segoe UI", Arial, sans-serif;
                font-size: 13px;
            }
            #titleLabel {
                font-size: 20px;
                font-weight: 700;
                color: #f8fafc;
            }
            #badgeLabel {
                background-color: #1e293b;
                color: #fbbf24;
                border: 1px solid #334155;
                border-radius: 10px;
                padding: 5px 12px;
                font-weight: 600;
            }
            #gameCard, #subCard {
                background-color: #182032;
                border: 1px solid #26324a;
                border-radius: 12px;
            }
            #instructionLabel {
                font-size: 14px;
                font-weight: 600;
                color: #cbd5e1;
            }
            #sectionTitle {
                font-weight: 700;
                color: #cbd5e1;
            }
            #mutedLabel {
                color: #94a3b8;
            }
            #statsLabel {
                font-weight: 600;
                color: #93c5fd;
            }
            #hintLabel {
                color: #c4b5fd;
                font-style: italic;
            }
            #feedbackNeutral {
                font-size: 14px;
                font-weight: 600;
                color: #e2e8f0;
            }
            #feedbackWin {
                font-size: 15px;
                font-weight: 700;
                color: #4ade80;
            }
            #feedbackLose {
                font-size: 15px;
                font-weight: 700;
                color: #f87171;
            }
            #feedbackHigh {
                font-size: 14px;
                font-weight: 700;
                color: #fb923c;
            }
            #feedbackLow {
                font-size: 14px;
                font-weight: 700;
                color: #38bdf8;
            }
            QLineEdit {
                background-color: #0f172a;
                border: 1.5px solid #334155;
                border-radius: 8px;
                padding: 6px 10px;
                font-size: 15px;
                font-weight: 600;
                color: #ffffff;
            }
            QLineEdit:focus {
                border-color: #60a5fa;
            }
            QComboBox {
                background-color: #182032;
                border: 1px solid #334155;
                border-radius: 8px;
                padding: 6px 10px;
                color: #e6edf7;
            }
            QPushButton#primaryBtn {
                background-color: #2563eb;
                color: #ffffff;
                border: none;
                border-radius: 8px;
                padding: 8px 16px;
                font-weight: 700;
            }
            QPushButton#primaryBtn:hover {
                background-color: #3b82f6;
            }
            QPushButton#primaryBtn:disabled {
                background-color: #334155;
                color: #94a3b8;
            }
            QPushButton#secondaryBtn {
                background-color: #233049;
                color: #e2e8f0;
                border: 1px solid #334155;
                border-radius: 8px;
                padding: 6px 14px;
                font-weight: 600;
            }
            QPushButton#secondaryBtn:hover {
                background-color: #2e3f5e;
            }
        """)

    def _set_feedback(self, text: str, style_name: str) -> None:
        self.feedback_label.setText(text)
        self.feedback_label.setObjectName(style_name)
        self.feedback_label.style().unpolish(self.feedback_label)
        self.feedback_label.style().polish(self.feedback_label)

    def _proximity_clue(self, guess: int) -> str:
        span = max(1, self.max_val - self.min_val)
        ratio = abs(guess - self.secret_number) / span
        if ratio <= 0.05:
            return "Proximity clue: Boiling hot! Within 5% of the target."
        if ratio <= 0.15:
            return "Proximity clue: Warm — getting close."
        if ratio <= 0.35:
            return "Proximity clue: Lukewarm — moderate distance."
        return "Proximity clue: Freezing cold — far away."

    def start_new_round(self) -> None:
        cfg = DIFFICULTY_CONFIG[self.difficulty_combo.currentText()]
        self.min_val = cfg["min_val"]
        self.max_val = cfg["max_val"]
        self.max_attempts = cfg["attempts"]
        self.attempts_remaining = self.max_attempts
        self.secret_number = random.randint(self.min_val, self.max_val)
        self.guesses.clear()

        self.guess_validator.setRange(self.min_val, self.max_val)
        self.instruction_label.setText(f"Guess a number between {self.min_val} and {self.max_val}:")
        self.attempts_label.setText(f"Attempts remaining: {self.attempts_remaining}")
        self.hint_label.setText("Proximity clue: waiting...")
        self.history_label.setText("No guesses yet.")
        self._set_feedback("New round started! Enter your guess.", "feedbackNeutral")

        self.guess_entry.clear()
        self.guess_entry.setEnabled(True)
        self.guess_btn.setEnabled(True)
        self.guess_entry.setFocus()

    def check_guess(self) -> None:
        if not self.guess_btn.isEnabled():
            return

        raw = self.guess_entry.text().strip()
        if not raw:
            self._set_feedback("Please enter a number first.", "feedbackNeutral")
            return

        try:
            guess = int(raw)
        except ValueError:
            self._set_feedback("Invalid input. Type a whole number.", "feedbackLose")
            self.guess_entry.clear()
            return

        if guess < self.min_val or guess > self.max_val:
            self._set_feedback(
                f"Out of range! Pick between {self.min_val} and {self.max_val}.",
                "feedbackNeutral",
            )
            self.guess_entry.clear()
            return

        self.guesses.append(guess)
        self.attempts_remaining -= 1
        self.attempts_label.setText(f"Attempts remaining: {self.attempts_remaining}")
        self.history_label.setText(", ".join(str(g) for g in self.guesses))
        self.guess_entry.clear()

        if guess == self.secret_number:
            cfg = DIFFICULTY_CONFIG[self.difficulty_combo.currentText()]
            used = self.max_attempts - self.attempts_remaining
            bonus = (self.attempts_remaining + 1) * 40
            round_points = cfg["base_points"] + bonus
            self.score += round_points
            if self.score > self.best_score:
                self.best_score = self.score

            self.score_label.setText(f"Score: {self.score}")
            self.best_label.setText(f"Best: {self.best_score}")
            self.hint_label.setText(f"Solved in {used} {'try' if used == 1 else 'tries'} (+{round_points} pts)!")
            self._set_feedback(f"Correct! {self.secret_number} was the number!", "feedbackWin")
            self._finish_round()
            return

        self.hint_label.setText(self._proximity_clue(guess))

        if self.attempts_remaining == 0:
            self._set_feedback(
                f"Game Over! The secret number was {self.secret_number}.",
                "feedbackLose",
            )
            self._finish_round()
            return

        if guess > self.secret_number:
            self._set_feedback("Too High! Aim lower.", "feedbackHigh")
        else:
            self._set_feedback("Too Low! Aim higher.", "feedbackLow")

        self.guess_entry.setFocus()

    def _finish_round(self) -> None:
        self.guess_entry.setEnabled(False)
        self.guess_btn.setEnabled(False)
        self.new_round_btn.setFocus()


def main() -> None:
    app = QApplication(sys.argv)
    game = GuessTheNumberGame()
    game.show()
    sys.exit(app.exec())


if __name__ == "__main__":
    main()