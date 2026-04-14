# Industrial Robot Vision System

## 📌 Project Description
This project is a real-time industrial automation system that detects products on a conveyor using computer vision and triggers an industrial robot based on encoder distance.

## ⚙️ System Architecture
- Camera detects product (black / yellow)
- Encoder tracks conveyor movement
- SQLite database controls system state
- Robot executes actions based on DB signals
- PyQt6 interface for operator control

## 🚀 Features
- Real-time object detection (OpenCV)
- Encoder-based distance triggering
- Multi-threaded system
- Database-driven robot control
- Industrial robot integration (Fairino)
- User interface (PyQt6)

## 🛠️ Technologies
Python, OpenCV, SQLite, PyQt6, WebSocket

## ▶️ Run
```bash
python main.py