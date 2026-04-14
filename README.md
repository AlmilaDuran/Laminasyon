# 🏭 Industrial Robot Vision & Conveyor Tracking System

## 📌 Overview

This project is a real-time industrial automation system that integrates **computer vision, encoder-based tracking, and industrial robot control** to automate product detection and handling on a moving conveyor.

The system detects products using a camera, identifies their type (black / yellow), and triggers a robot based on **precise distance calculation from encoder data**, ensuring reliable operation in dynamic production environments.

---

## ⚙️ System Architecture

```
Camera → Detection → SQLite DB → Robot Control → Robot
                 ↑
              Encoder
```

* **Camera Thread** → detects products in real-time
* **Encoder Thread** → tracks conveyor movement
* **SQLite Database** → central communication layer
* **Robot Control** → reads DB and triggers IO
* **UI (PyQt6)** → operator interface

---

## 🚀 Key Features

* 🎯 Real-time object detection (OpenCV)
* 📏 Encoder-based distance triggering
* 🔁 Multi-threaded architecture
* 🧠 State machine based control logic
* 🗄️ Database-driven system (SQLite)
* 🤖 Industrial robot integration (Fairino)
* 🖥️ Operator control panel (PyQt6)

---

## 🧠 Core Logic

The system uses a **state machine** to ensure precise and reliable triggering:

* `WAIT_PRODUCT` → waits for product detection
* `WAIT_DISTANCE` → waits for conveyor movement

✔ Only one trigger per product
✔ Distance-based re-triggering
✔ System works only when armed

This prevents false triggers and ensures stable operation in real production lines.

---

## 📷 Detection System

* Region of Interest (ROI) based detection

* **Black detection:**

  * Grayscale conversion
  * Gaussian blur
  * Threshold + morphology

* **Yellow detection:**

  * HSV color filtering

Designed to be robust against noise and lighting variations.

---

## 📏 Encoder Integration

* Data received via WebSocket

* Tracks:

  * Position (`conveyor_encoder_pos`)
  * Speed (`conveyor_speed`)

* Handles:

  * Encoder reset situations
  * Continuous real-time updates

---

## 🗄️ Database Architecture

SQLite is used as a **central control layer** between all components.

### Tables:

* `io_panel`

  * DO / AO / DI states
* `system_state`

  * Selected product
  * Conveyor speed

### Advantages:

* Modular system design
* Easy debugging
* Scalable architecture
* Decoupled components

---

## 🤖 Robot Control Logic

* Robot is controlled via database (not direct commands)
* DO signals are triggered through DB updates
* Program selection based on product:

| Product Code | Robot Program |
| ------------ | ------------- |
| 11644        | siyah.lua     |
| 73101        | yellow.lua    |

---

## 🖥️ User Interface

Developed using **PyQt6**:

* Product selection screen
* Speed input (numpad)
* DO / AO control panel
* DI monitoring

Designed for industrial touch screen usage.

---

## 🛠️ Technologies

* Python
* OpenCV
* SQLite
* PyQt6
* WebSocket
* Industrial Robot API (Fairino)

---

## ▶️ Run

```bash
python main.py
```

---

## 📂 Project Structure

```
main.py              → main system startup  
camera_thread.py     → vision & detection  
encoder.py           → encoder tracking  
robot_control.py     → DB → robot IO sync  
program_control.py   → robot program control  
system_db.py         → database layer  
ui.py                → operator interface  
ui_components.py     → UI components  
```

---

## 🎯 Why This Project Matters

This project demonstrates:

* Real-world industrial automation design
* Integration of vision + motion + robotics
* Reliable triggering logic using encoder data
* Scalable and maintainable system architecture

This is not a simulation — it is designed for **real production environments**.

---

## 📷 Screenshots

(Add system screenshots here)
