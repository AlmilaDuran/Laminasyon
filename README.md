# 🏭 Endüstriyel Robot Görü ve Konveyör Takip Sistemi

## 📌 Genel Bakış

Bu proje, konveyör üzerinde hareket eden ürünlerin kamera ile tespit edilerek, encoder verisi kullanılarak mesafe bazlı tetikleme yapan ve endüstriyel robot ile senkron çalışan gerçek zamanlı bir otomasyon sistemidir.

Sistem, görüntü işleme (OpenCV) ile ürün tipini (siyah / sarı) belirler ve robotu doğru zamanda tetikleyerek üretim hattında güvenilir ve kararlı bir çalışma sağlar.

---

## ⚙️ Sistem Mimarisi

```
Kamera → Tespit → SQLite Veritabanı → Robot Kontrol → Robot
                    ↑
                 Encoder
```

* **Camera Thread** → gerçek zamanlı ürün tespiti
* **Encoder Thread** → konveyör hareket takibi
* **SQLite** → sistemin merkezi kontrol katmanı
* **Robot Control** → veritabanını okuyarak IO tetikler
* **PyQt6 Arayüz** → operatör kontrol paneli

---

## 🚀 Temel Özellikler

* 🎯 Gerçek zamanlı nesne tespiti (OpenCV)
* 📏 Encoder tabanlı mesafe kontrolü
* 🔁 Multi-thread (çok iş parçacıklı yapı)
* 🧠 State machine (durum makinesi) ile kontrol
* 🗄️ Veritabanı (SQLite) üzerinden sistem yönetimi
* 🤖 Endüstriyel robot entegrasyonu (Fairino)
* 🖥️ Operatör arayüzü (PyQt6)

---

## 🧠 Çalışma Mantığı

Sistem, hatalı tetiklemeleri önlemek için bir **durum makinesi (state machine)** kullanır:

* `WAIT_PRODUCT` → ürün beklenir
* `WAIT_DISTANCE` → belirli mesafe beklenir

✔ Her ürün için yalnızca 1 tetikleme
✔ Mesafe bazlı yeniden aktif olma
✔ Sistem yalnızca hazır (armed) durumdayken çalışır

---

## 📷 Görüntü İşleme

* ROI (Region of Interest) kullanımı

* **Siyah tespit:**

  * Grayscale
  * Gaussian blur
  * Threshold + morfolojik işlemler

* **Sarı tespit:**

  * HSV renk filtreleme

Bu yapı, farklı ışık koşullarında stabil çalışacak şekilde tasarlanmıştır.

---

## 📏 Encoder Entegrasyonu

* WebSocket üzerinden veri alınır

* Takip edilen veriler:

  * Konum (encoder)
  * Hız

* Özellikler:

  * Reset durumlarını algılama
  * Sürekli veri güncelleme

---

## 🗄️ Veritabanı Yapısı

SQLite, sistemin merkezi haberleşme katmanı olarak kullanılmıştır.

### Tablolar:

* `io_panel`

  * DO / AO / DI kontrolü
* `system_state`

  * Ürün bilgisi
  * Hız bilgisi

### Avantajlar:

* Modüler yapı
* Kolay hata ayıklama
* Ölçeklenebilir sistem
* Bileşenler arası bağımsızlık

---

## 🤖 Robot Kontrol

* Robot doğrudan değil, veritabanı üzerinden kontrol edilir
* DO sinyalleri DB üzerinden tetiklenir
* Ürüne göre program seçimi yapılır:

| Ürün Kodu | Robot Programı |
| --------- | -------------- |
| 11644     | siyah.lua      |
| 73101     | yellow.lua     |

---

## 🖥️ Kullanıcı Arayüzü

PyQt6 ile geliştirilmiştir:

* Ürün seçimi
* Hız girişi (numpad)
* DO / AO kontrol paneli
* DI izleme

Endüstriyel dokunmatik ekranlara uygun olarak tasarlanmıştır.

---

## 🛠️ Kullanılan Teknolojiler

* Python
* OpenCV
* SQLite
* PyQt6
* WebSocket
* Fairino Robot API

---

## ▶️ Çalıştırma

```
python main.py
```

---

## 📂 Proje Yapısı

* main.py → sistem başlangıcı
* camera_thread.py → görüntü işleme
* encoder.py → encoder takibi
* robot_control.py → robot IO kontrolü
* program_control.py → robot program yönetimi
* system_db.py → veritabanı yönetimi
* ui.py → arayüz
* ui_components.py → UI bileşenleri

---

## 🎯 Projenin Önemi

Bu proje:

* Gerçek bir üretim hattı senaryosunu ele alır
* Görüntü işleme + hareket kontrolü + robot entegrasyonunu birleştirir
* Sahada kullanılabilir, kararlı bir sistem mimarisi sunar

Simülasyon değil, **gerçek endüstriyel uygulama** odaklıdır.
