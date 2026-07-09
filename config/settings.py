# Configuration settings for GestureDesk

# Webcam parameters
WEBCAM_INDEX = 0
FRAME_WIDTH = 1280
FRAME_HEIGHT = 720

# MediaPipe Hand Detector settings
MIN_DETECTION_CONFIDENCE = 0.7
MIN_TRACKING_CONFIDENCE = 0.7
MAX_NUM_HANDS = 1

# Gesture scaling thresholds (distance in pixels on 640x480 resolution)
# Pinch minimum: fingers close together
# Pinch maximum: fingers fully apart
PINCH_MIN_DIST = 20.0
PINCH_MAX_DIST = 160.0

# Cooldown durations in seconds
SCREENSHOT_COOLDOWN = 5.0
PLAY_PAUSE_COOLDOWN = 2.0
