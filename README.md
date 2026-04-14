# Endüstriyel Robot Görü ve Konveyör Takip Sistemi

## Gerçek Zamanlı Ürün Tespiti ve Robot Senkronizasyonu

Bu proje, konveyör bant üzerinde hareket eden ürünlerin kamera ile tespit edilerek, encoder tabanlı mesafe kontrolü sayesinde endüstriyel robotun hassas ve senkronize bir şekilde tetiklenmesini sağlayan kapsamlı bir otomasyon sistemidir.

Sistem, OpenCV tabanlı görüntü işleme, multi-thread mimari, state machine kontrolü ve SQLite veritabanı üzerinden modüler haberleşmeyi bir araya getirerek üretim hattında yüksek güvenilirlik ve kararlılık sağlar.

---

## Özellikler

- Gerçek zamanlı ürün tespiti (Siyah / Sarı)
- Encoder tabanlı hassas mesafe kontrolü ve tetikleme
- Her ürün için tek seferlik tetikleme garantisi
- State Machine ile robust ve hataya dayanıklı çalışma mantığı
- Multi-thread mimari (Kamera + Encoder + Robot Kontrol)
- Merkezi veritabanı tabanlı iletişim (SQLite)
- Fairino endüstriyel robot entegrasyonu
- Profesyonel operatör arayüzü (PyQt6)
- Endüstriyel dokunmatik ekranlara uygun tasarım
- Değişen ışık koşullarına dayanıklı görüntü işleme algoritmaları

---

## Sistem Mimarisi

```mermaid id="mermaid01"
graph TD
    A[Kamera] --> B[Camera Thread - OpenCV Tespit]
    C[Encoder] --> D[Encoder Thread - WebSocket]
    B --> E[SQLite Veritabanı]
    D --> E
    E --> F[Robot Control Module]
    F --> G[Fairino Robot]
    H[PyQt6 Arayuz] --> E
    E --> H
    camera_thread.py         → Gerçek zamanlı görüntü işleme ve ürün tespiti
encoder.py               → Encoder verisi takibi ve mesafe hesaplama
system_db.py             → Merkezi veritabanı yönetimi
robot_control.py         → Robot IO tetikleme ve kontrol
program_control.py       → Ürün tipine göre robot programı yönetimi
ui.py + ui_components.py → Operatör kontrol arayüzü
WAIT_PRODUCT  → Ürün kamerada beklenir
WAIT_DISTANCE → Belirli encoder mesafesi tamamlanana kadar beklenir
TRIGGER       → Robot tetiklenir ve sistem yeniden silahlandırılır
- Her ürün için yalnızca bir kez tetikleme
- Encoder reset durumlarının algılanması
- Sistem yalnızca "Armed" durumdayken çalışır
- Mesafe bazlı otomatik yeniden aktifleşme
- ROI (Region of Interest) tanımlı çalışma alanı
- Siyah ürün: Grayscale + Gaussian Blur + Threshold + Morphology
- Sarı ürün: HSV renk filtreleme
- Değişken ışık koşullarına dayanıklı yapı
Ana Tablolar:
- io_panel     → Digital & Analog I/O kontrolü
- system_state → Ürün tipi, hız ve sistem durumu

Avantajlar:
- Modüler yapı
- Kolay debug
- Yüksek ölçeklenebilirlik
- Fairino robot entegrasyonu
- DB üzerinden IO kontrolü
- Ürün tipine göre otomatik program seçimi
- Ürün seçimi
- Hız girişi (numpad)
- DO / AO kontrol paneli
- DI izleme
- Sistem durumu ve alarm ekranı
Python 3
OpenCV
PyQt6
SQLite3
WebSocket
Fairino Robot API
Threading & State Machine
pip install opencv-python pyqt6 websockets
python main.py
Endustriyel-Robot-Goru-Sistemi/
├── main.py
├── camera_thread.py
├── encoder.py
├── robot_control.py
├── program_control.py
├── system_db.py
├── ui.py
├── ui_components.py
├── config/
├── logs/
└── assets/
Projenin Amacı

Bu proje, görüntü işleme, hareket kontrolü ve endüstriyel robot entegrasyonunun gerçek bir üretim hattında nasıl uygulanabileceğini göstermektedir.

Kararlı, ölçeklenebilir ve sahada kullanılabilir bir otomasyon mimarisi sunar.