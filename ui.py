import sys
import random
from PyQt6.QtWidgets import (
    QApplication, QWidget, QLabel, QPushButton,
    QVBoxLayout, QStackedLayout, QScrollArea,
    QHBoxLayout
)
from PyQt6.QtCore import Qt, QTimer
from PyQt6.QtGui import QPixmap

from ui_components import (
    open_numpad,
    create_toggle,  
    create_ao_button,
    create_di_label,
    update_di_label
)

from system_db import set_io, set_urun, set_hiz, get_panel


from point_manager import set_pick_point


def set_do(i, val):
    set_io(f"DO{i}", val)

def set_ao(i, val):
    set_io(f"AO{i}", val)


def start_ui():
    app = QApplication(sys.argv)

    app.setStyleSheet("""
    QWidget {
        background-color: #f5f7fa;
    }

    QPushButton {
        background-color: #1f6fb2;
        color: white;
        font-size: 18px;
        border-radius: 12px;
        padding: 10px;
    }

    QPushButton:hover {
        background-color: #27ae60;
    }

    QLabel {
        font-size: 18px;
        font-weight: bold;
    }
    """)

    window = QWidget()
    window.resize(1000, 600)

    stack = QStackedLayout()

    # =========================
    # ANA SAYFA
    # =========================
    main_page = QWidget()
    main_layout = QVBoxLayout()
    main_layout.setAlignment(Qt.AlignmentFlag.AlignCenter)
    main_layout.setSpacing(20)

    logo = QLabel()
    pixmap = QPixmap("/home/developer/Laminasyon/mnd_robotics_logo.jpg")

    logo.setPixmap(pixmap.scaled(
        420, 220,
        Qt.AspectRatioMode.KeepAspectRatio,
        Qt.TransformationMode.SmoothTransformation
    ))
    logo.setAlignment(Qt.AlignmentFlag.AlignCenter)

    def menu_btn(text):
        b = QPushButton(text)
        b.setFixedSize(250, 70)
        return b

    btn_urun = menu_btn("ÜRÜN")
    btn_hiz = menu_btn("HIZ")
    btn_cikis = menu_btn("I/O")

    
    btn_pick = menu_btn("PICK AYARLA")

    main_layout.addWidget(logo)
    main_layout.addSpacing(20)
    main_layout.addWidget(btn_urun)
    main_layout.addWidget(btn_hiz)
    main_layout.addWidget(btn_cikis)

   
    main_layout.addWidget(btn_pick)

    def open_speed():
        value = open_numpad()
        if value is not None:
            set_hiz(value)

    btn_hiz.clicked.connect(open_speed)

    #  PICK BUTON ACTION
    btn_pick.clicked.connect(set_pick_point)

    main_page.setLayout(main_layout)

    # =========================
    # ÜRÜN SAYFA
    # =========================
    urun_page = QWidget()
    urun_layout = QVBoxLayout()

    scroll = QScrollArea()
    content = QWidget()
    v = QVBoxLayout()

    urunler = ["11644", "73101"]

    for _ in range(18):
        urunler.append(str(random.randint(10000, 99999)))

    for kod in urunler:
        b = QPushButton(kod)
        b.setFixedHeight(50)
        b.clicked.connect(lambda _, k=kod: set_urun(k))
        v.addWidget(b)

    content.setLayout(v)
    scroll.setWidget(content)
    scroll.setWidgetResizable(True)

    urun_layout.addWidget(scroll)

    back = QPushButton("GERİ")
    back.clicked.connect(lambda: stack.setCurrentIndex(0))
    urun_layout.addWidget(back)

    urun_page.setLayout(urun_layout)

    # =========================
    # I/O SAYFA
    # =========================
    cikis_page = QWidget()
    cikis_layout = QVBoxLayout()

    scroll2 = QScrollArea()
    scroll2.setWidgetResizable(True)
    scroll2.setStyleSheet("border:none;")

    content2 = QWidget()

    row = QHBoxLayout()
    row.setSpacing(30)
    row.setAlignment(Qt.AlignmentFlag.AlignTop)

    di_labels = []

    # DO
    do_col = QVBoxLayout()
    do_col.addWidget(QLabel("DİJİTAL ÇIKIŞ (DO)"))

    for i in range(16):
        do_col.addWidget(
            create_toggle(
                f"DO{i}",
                callback=lambda state, i=i: set_do(i, state)
            )
        )

    # AO
    ao_col = QVBoxLayout()
    ao_col.setAlignment(Qt.AlignmentFlag.AlignTop)
    ao_col.addWidget(QLabel("ANALOG ÇIKIŞ (AO)"))

    for i in range(2):
        btn = create_ao_button(
            i,
            callback=lambda val, i=i: set_ao(i, val)
        )
        btn.setFixedWidth(180)
        ao_col.addWidget(btn)

    # DI
    di_col = QVBoxLayout()
    di_col.addWidget(QLabel("DİJİTAL GİRİŞ (DI)"))

    for i in range(16):
        lbl = create_di_label(i)
        di_labels.append(lbl)
        di_col.addWidget(lbl)

    row.addStretch(2)
    row.addLayout(do_col)

    row.addStretch(3)
    row.addLayout(ao_col)

    row.addStretch(3)
    row.addLayout(di_col)

    row.addStretch(2)

    content2.setLayout(row)
    scroll2.setWidget(content2)

    cikis_layout.addWidget(scroll2)

    back2 = QPushButton("GERİ")
    back2.clicked.connect(lambda: stack.setCurrentIndex(0))
    cikis_layout.addWidget(back2)

    cikis_page.setLayout(cikis_layout)

    # =========================
    # DB → UI REFRESH
    # =========================
    def refresh_ui():
        rows = get_panel()

        for row in rows:
            id, do_name, do_val, ao_name, ao_val, di_name, di_val, updated = row

            if id-1 < len(di_labels):
                update_di_label(di_labels[id-1], di_name, di_val)

    timer = QTimer()
    timer.timeout.connect(refresh_ui)
    timer.start(200)

    # =========================
    # STACK
    # =========================
    stack.addWidget(main_page)
    stack.addWidget(urun_page)
    stack.addWidget(cikis_page)

    btn_urun.clicked.connect(lambda: stack.setCurrentIndex(1))
    btn_cikis.clicked.connect(lambda: stack.setCurrentIndex(2))

    window.setLayout(stack)
    window.show()

    sys.exit(app.exec())