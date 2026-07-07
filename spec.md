GestureDesk/
│
├── app.py                     # Main application entry point & orchestrator
├── requirements.txt           # Project dependencies
├── README.md                  # Project documentation (empty)
├── spec.md                    # Project specification (this file)
├── .gitignore                 # Git ignored files
│
├── config/
│   └── settings.py            # Application configuration and thresholds
│
├── detector/
│   └── hand_detector.py       # Hand detection and landmark extraction
│
├── gestures/
│   ├── finger_counter.py      # Finger state detection (Open/Closed)
│   └── gesture_classifier.py  # Gesture recognition logic (depends on finger states)
│
├── controllers/
│   ├── volume.py              # System volume control
│   ├── brightness.py          # Screen brightness control
│   ├── media.py               # Play/Pause media control
│   └── screenshot.py          # Screenshot capture
│
├── ui/
│   ├── overlay.py             # Draw landmarks, indicators, and alerts
│   └── dashboard.py           # Dashboard status display (FPS, states)
│
├── utils/
│   ├── math_utils.py          # Distance scaling and line mappings
│   ├── fps.py                 # FPS calculation
│   └── cooldown.py            # Reusable trigger cooldown tracking controller
│
├── screenshots/               # Directory where screenshots are saved
└── assets/
    └── icons/                 # Graphics/icons (optional)

Project Description

GestureDesk is a real-time gesture-based desktop controller built with Python, OpenCV, and MediaPipe. Using a webcam, it detects hand gestures (either left or right hand) and translates them into desktop automation actions. The project is structured with a decoupled, module-based design.

Execution Flow

app.py (Main orchestrator loop)
  ↓
Captures camera frame via OpenCV
  ↓
detector/hand_detector.py (Locates hand landmarks if visible)
  ↓
gestures/finger_counter.py (Identifies whether individual fingers are raised)
  ↓
gestures/gesture_classifier.py (Evaluates finger states and distances to select gesture)
  ↓
controllers/* (Triggers system sound, system brightness, media state, or captures screenshots)
  ↓
ui/overlay.py (Draws graphical overlays & indicators over original frame)
  ↓
OpenCV Display (Exhibits frame inside GUI window)

Gesture Mappings & Cooldowns

1. Continuous Gestures (Continuous scaling):
   - 🤏 Thumb + Index Pinch: Volume Adjust (scaled between min and max pinch widths)
   - 🤏 Thumb + Middle Pinch: Brightness Adjust (scaled between min and max pinch widths)
   - Note: Works with either hand. Left/Right hand checks are decoupled.

2. Discrete Gestures (Instant execution with cooldown filters):
   - 👍 Thumbs Up: Play/Pause emulated media key (Cooldown: 2 seconds)
   - ✌️ Peace Sign: Captures screenshot (Cooldown: 3 seconds, saved inside `screenshots/`)

Tech Stack
- Language: Python 3.x
- Computer Vision: OpenCV (opencv-python)
- Landmark Tracker: MediaPipe (mediapipe)
- Calculation: NumPy (numpy)
- Volume Integration: Pycaw (pycaw)
- Brightness Integration: screen-brightness-control
- OS Simulation: PyAutoGUI (pyautogui)
- System: Windows OS