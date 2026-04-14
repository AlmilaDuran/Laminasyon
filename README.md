# Endüstriyel Robot Görü ve Konveyör Takip Sistemi

## Gerçek Zamanlı Ürün Tespiti ve Robot Senkronizasyonu

Bu proje, konveyör bant üzerinde hareket eden ürünlerin kamera ile tespit edilerek, encoder tabanlı mesafe kontrolü sayesinde endüstriyel robotun hassas ve senkronize bir şekilde tetiklenmesini sağlayan kapsamlı bir otomasyon sistemidir.

Sistem, OpenCV tabanlı görüntü işleme, multi-thread mimari, state machine kontrolü ve SQLite veritabanı üzerinden modüler haberleşmeyi bir araya getirerek üretim hattında yüksek güvenilirlik ve kararlılık sağlar.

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

## Sistem Mimarisi

```mermaid
graph TD
    A[Kamera] --> B[Camera Thread<br/>OpenCV Tespit]
    C[Encoder] --> D[Encoder Thread<br/>WebSocket]
    B & D --> E[SQLite Veritabanı]
    E --> F[Robot Control Module]
    F --> G[Fairino Robot]
    H[PyQt6 Arayüz] <--> E
    
    | Modül                    | Görev                                         |
| ------------------------ | --------------------------------------------- |
| camera_thread.py         | Gerçek zamanlı görüntü işleme ve ürün tespiti |
| encoder.py               | Encoder verisi takibi ve mesafe hesaplama     |
| system_db.py             | Merkezi veritabanı yönetimi                   |
| robot_control.py         | Robot IO tetikleme ve kontrol                 |
| program_control.py       | Ürün tipine göre robot programı yönetimi      |
| ui.py + ui_components.py | Operatör kontrol arayüzü                      |

Çalışma Mantığı

Sistem, hatalı tetiklemeleri önlemek için State Machine kullanır:

WAIT_PRODUCT — Ürün kamerada beklenir
WAIT_DISTANCE — Belirli encoder mesafesi tamamlanana kadar beklenir
TRIGGER — Robot tetiklenir ve sistem yeniden silahlandırılır
Güvenlik ve Kararlılık Özellikleri
Her ürün için yalnızca bir kez tetikleme
Encoder reset durumlarının algılanması
Sistem yalnızca "Armed" durumdayken çalışır
Mesafe bazlı otomatik yeniden aktifleşme
Görüntü İşleme
ROI (Region of Interest) tanımlı çalışma alanı
Siyah ürün tespiti: Grayscale + Gaussian Blur + Threshold + Morfolojik işlemler
Sarı ürün tespiti: HSV renk uzayı filtreleme
Farklı aydınlatma koşullarına karşı optimize edilmiş stabil algoritmalar
Veritabanı Yapısı

SQLite, tüm bileşenler arası haberleşmenin merkezi katmanı olarak kullanılmaktadır.

Ana Tablolar
io_panel → Digital & Analog I/O kontrolü
system_state → Ürün tipi, hız, sistem durumu ve konfigürasyon
Avantajlar
Modüler ve gevşek bağlı mimari
Kolay izlenebilirlik ve hata ayıklama
Yüksek ölçeklenebilirlik
Robot Entegrasyonu
Fairino robot ile tam entegrasyon
Doğrudan robot API çağrısı yerine veritabanı üzerinden IO kontrolü
Ürün tipine göre otomatik robot programı seçimi
Kullanıcı Arayüzü

PyQt6 ile geliştirilen modern ve kullanıcı dostu arayüz şunları içermektedir:

Ürün tipi seçimi
Konveyör hız girişi (numpad)
Digital / Analog Output kontrol paneli
Digital Input izleme
Sistem durumu ve alarm gösterimi
Kullanılan Teknolojiler
Python 3
OpenCV
PyQt6
SQLite3
WebSocket
Fairino Robot API
Threading & State Machine
Kurulum ve Çalıştırma
Gereksinimler
pip install opencv-python pyqt6 websockets
Çalıştırma
python main.py
Proje Dosya Yapısı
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

Bu proje, görüntü işleme, hareket kontrolü ve endüstriyel robot entegrasyonunun gerçek bir üretim hattı senaryosunda nasıl başarılı bir şekilde birleştirilebileceğini göstermektedir.

Sahada kullanılabilir, kararlı ve ölçeklenebilir bir sistem mimarisi sunarak endüstriyel otomasyon projelerine örnek teşkil etmektedir.