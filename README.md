# 🖐️ GestureOS

Control your Windows PC using hand gestures.

GestureOS is a computer vision project that replaces traditional mouse interactions with real-time hand gestures using a webcam. The application detects hand landmarks, interprets gestures, and converts them into desktop actions such as cursor movement, clicking, scrolling, and media control.

---

## 🎥 Demo

> *(Add your demo GIF or video here)*

![GestureOS Demo](assets/demo.gif)

---

# ✨ Features

- 🖱️ Cursor movement using hand tracking
- 👆 Left Click
- 👉 Right Click
- 🖐️ Scroll Control
- 🎵 Media Controls
- 📷 Real-time hand landmark detection
- ⚡ Low-latency gesture recognition
- 🖥️ Works on Windows

---

# 🛠️ Tech Stack

| Technology | Purpose |
|------------|----------|
| Python | Core application |
| OpenCV | Camera processing |
| MediaPipe | Hand landmark detection |
| PyAutoGUI | Mouse automation |
| NumPy | Mathematical operations |

---

# 📂 Project Structure

```
GestureOS
│
├── assets
│   └── models
│
├── core
│   ├── hand_tracker.py
│   ├── gesture_detector.py
│   ├── mouse_controller.py
│   ├── media_controller.py
│   └── scroll_controller.py
│
├── utils
│   └── smoothing.py
│
├── main.py
├── requirements.txt
└── README.md
```

---

# 🚀 Installation

Clone the repository

```bash
git clone https://github.com/anujShenoy9/GestureOS.git
```

Move into the project

```bash
cd GestureOS
```

Install dependencies

```bash
pip install -r requirements.txt
```

Run

```bash
python main.py
```

---

# ⚙️ How it Works

1. Webcam captures live video.
2. MediaPipe detects hand landmarks.
3. Gestures are classified.
4. Gesture commands are translated into mouse or media actions.
5. Windows receives the commands as standard input events.

---

# 🧠 Challenges

Some of the engineering challenges while building GestureOS included:

- Reducing cursor jitter
- Designing reliable gesture recognition
- Preventing accidental clicks
- Maintaining real-time performance
- Mapping hand movement to screen coordinates
- Smoothing noisy landmark data

---

# 📈 Future Improvements

- Gesture customization
- Multi-hand support
- AI-based gesture recognition
- Application shortcuts
- Cross-platform support
- Voice + Gesture hybrid control

---

# 🤝 Contributing

Suggestions and improvements are always welcome.

Feel free to fork the repository and submit a pull request.

---

# 📄 License

This project is licensed under the MIT License.
