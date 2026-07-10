# GestureDesk

A real-time gesture-based Windows desktop controller built with Python, OpenCV, and MediaPipe. Point a webcam at your hand to control volume, brightness, media playback, and take screenshots — no mouse or keyboard required.

---

## ✨ Features

| Gesture | Action |
|---|---|
| 🤏 Thumb + Index Pinch | Adjust system **Volume** |
| 🤏 Thumb + Middle Pinch | Adjust screen **Brightness** |
| 👍 Thumbs Up | **Play / Pause** media (2s cooldown) |
| ✌️ Peace Sign | **Capture Screenshot** (5s cooldown) |

- Works with **either hand** — no left/right hand detection required
- Live FPS counter and gesture HUD overlay
- Volume and brightness progress bar indicators
- Screenshot saved automatically inside `screenshots/`

---

## 🐍 Python Version Requirement

> **Python 3.11 is required.**

MediaPipe's `mp.solutions` API (used for hand landmark tracking) is **not available in Python 3.12+ or newer versions of mediapipe (>= 0.10.15)**. This project pins `mediapipe==0.10.14` and requires **Python 3.11** for full compatibility.

---

## 🚀 Setup Instructions

### 1. Install Python 3.11

Download the Python 3.11 installer from:  
👉 https://www.python.org/downloads/release/python-3119/

During installation, check **"Add Python to PATH"**.

### 2. Clone / Download the Project

```bash
git clone https://github.com/yourname/GestureDesk.git
cd GestureDesk
```

### 3. Create a Virtual Environment using Python 3.11

On Windows, use the `py` launcher to target the correct version:

```powershell
py -3.11 -m venv .venv
```

Or specify the full path if `py` launcher doesn't list 3.11:

```powershell
& "C:\Users\<YourUser>\AppData\Local\Programs\Python\Python311\python.exe" -m venv .venv
```

### 4. Activate the Virtual Environment

```powershell
.venv\Scripts\Activate.ps1
```

### 5. Install Dependencies

```powershell
pip install -r requirements.txt
```

This will install `mediapipe==0.10.14` (pinned) along with OpenCV, pycaw, and all other required packages.

### 6. Run the Application

```powershell
python app.py
```

Point your hand at the webcam. Press **`q`** on the OpenCV window to exit.

---

## 🧪 Running Unit Tests

```powershell
python -m unittest tests/test_gesture_logic.py
```

Expected output: `Ran 9 tests in ~0.003s — OK`

---

## 📁 Project Structure

```
GestureDesk/
├── app.py                       # Main orchestrator entry point
├── requirements.txt             # Pinned dependencies
├── README.md                    # This file
├── spec.md                      # Project specification
├── config/
│   └── settings.py              # Camera, confidence, cooldown config
├── detector/
│   └── hand_detector.py         # MediaPipe hand detection wrapper
├── gestures/
│   ├── finger_counter.py        # Open/Closed state per finger
│   └── gesture_classifier.py   # Maps finger states to commands
├── controllers/
│   ├── volume.py                # Pycaw volume control
│   ├── brightness.py            # Monitor brightness control
│   ├── media.py                 # Play/Pause keypress
│   └── screenshot.py           # Screen capture
├── ui/
│   ├── overlay.py               # HUD bars, alerts, gesture display
│   └── dashboard.py             # Status panel
├── utils/
│   ├── cooldown.py              # Reusable cooldown manager
│   ├── fps.py                   # Rolling FPS calculator
│   └── math_utils.py            # Distance and range mapping
├── tests/
│   └── test_gesture_logic.py    # Unit tests (no webcam needed)
└── screenshots/                 # Auto-saved screenshots
```

---

## 🛠️ Tech Stack

- **Python 3.11**
- **OpenCV** (`opencv-python`) – Camera feed and drawing
- **MediaPipe** `0.10.14` – 21-point hand landmark tracking
- **NumPy** – Distance calculations
- **Pycaw** – Windows Core Audio volume API
- **screen-brightness-control** – Monitor brightness
- **PyAutoGUI** – Media keys and screenshots