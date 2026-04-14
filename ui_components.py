from PyQt6.QtWidgets import QPushButton, QLabel, QDialog, QVBoxLayout, QLineEdit, QHBoxLayout
from PyQt6.QtCore import Qt


# =========================
# NUMPAD
# =========================
class NumpadDialog(QDialog):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Değer Gir")
        self.setFixedSize(300, 350)

        layout = QVBoxLayout()

        self.display = QLineEdit()
        self.display.setStyleSheet("font-size:20px; color:black; background:white;")
        layout.addWidget(self.display)

        buttons = ["7","8","9","4","5","6","1","2","3","0",".","C"]

        for i in range(0, len(buttons), 3):
            row = QHBoxLayout()
            for b in buttons[i:i+3]:
                btn = QPushButton(b)
                btn.setFixedSize(70, 50)

                if b == "C":
                    btn.clicked.connect(self.display.clear)
                else:
                    btn.clicked.connect(lambda _, t=b: self.display.setText(self.display.text()+t))

                row.addWidget(btn)
            layout.addLayout(row)

        ok = QPushButton("TAMAM")
        ok.clicked.connect(self.accept)
        layout.addWidget(ok)

        self.setLayout(layout)

    def get_value(self):
        try:
            return float(self.display.text())
        except:
            return None


def open_numpad():
    dialog = NumpadDialog()
    if dialog.exec():
        return dialog.get_value()
    return None


# =========================
# DO TOGGLE
# =========================
def create_toggle(text, callback=None):
    btn = QPushButton(f"{text} OFF")
    btn.setCheckable(True)
    btn.setFixedSize(110, 45)

    btn.setStyleSheet("""
        QPushButton {
            background-color: #e74c3c;
            color: white;
            border-radius: 8px;
        }
        QPushButton:checked {
            background-color: #2ecc71;
        }
    """)

    def clicked():
        state = btn.isChecked()
        btn.setText(f"{text} ON" if state else f"{text} OFF")

        if callback:
            callback(state)

    btn.clicked.connect(clicked)
    return btn


# =========================
# AO BUTTON
# =========================
def create_ao_button(index, callback=None):
    btn = QPushButton(f"AO{index}: 0")
    btn.setFixedSize(130, 50)

    btn.setStyleSheet("""
        background-color: #f39c12;
        color: white;
        border-radius: 10px;
    """)

    def set_value():
        value = open_numpad()
        if value is not None:
            btn.setText(f"AO{index}: {value}")

            if callback:
                callback(value)

    btn.clicked.connect(set_value)
    return btn


# =========================
# DI LABEL
# =========================
def create_di_label(index):
    lbl = QLabel(f"DI{index} OFF")
    lbl.setFixedSize(110, 45)
    lbl.setAlignment(Qt.AlignmentFlag.AlignCenter)

    lbl.setStyleSheet("""
        background-color: #e74c3c;
        color: white;
        border-radius: 8px;
    """)

    return lbl


def update_di_label(lbl, index, state):
    if state:
        lbl.setText(f"DI{index} ON")
        lbl.setStyleSheet("background:#2ecc71; color:white; border-radius:8px;")
    else:
        lbl.setText(f"DI{index} OFF")
        lbl.setStyleSheet("background:#e74c3c; color:white; border-radius:8px;")