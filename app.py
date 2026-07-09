import sys
import os
import subprocess

# Auto-redirect to virtual environment if run with global python that lacks compatible mediapipe
try:
    import mediapipe as mp
    _ = mp.solutions.hands
except (ImportError, AttributeError):
    # Check if we have .venv python available in the project directory
    project_dir = os.path.dirname(os.path.abspath(__file__))
    venv_py = os.path.join(project_dir, ".venv", "Scripts", "python.exe")
    if os.path.exists(venv_py) and sys.executable != os.path.abspath(venv_py):
        print("Detected incompatible Python environment or missing MediaPipe solutions.")
        print(f"Rerunning the app using the virtual environment ({venv_py})...")
        try:
            # Construct a safe rerun command using the absolute script path
            script_path = os.path.abspath(__file__)
            cmd = [venv_py, script_path] + sys.argv[1:]
            result = subprocess.run(cmd, check=False)
            sys.exit(result.returncode)
        except Exception as e:
            print(f"Failed to auto-restart inside virtual environment: {e}")
            sys.exit(1)
    else:
        print("Error: MediaPipe solutions API is not found.")
        print("Please ensure you are running python in a compatible Python 3.11 virtual environment")
        print("with 'mediapipe==0.10.14' installed as specified in the README.")
        sys.exit(1)

import cv2
import time
from config import settings
from detector.hand_detector import HandDetector
from gestures.finger_counter import get_finger_state
from gestures.gesture_classifier import classify_gesture
from controllers.volume import get_volume, set_volume
from controllers.brightness import get_brightness, set_brightness
from controllers.media import toggle_play_pause
from controllers.screenshot import capture_screenshot
from ui.overlay import draw_hud, draw_volume_bar, draw_brightness_bar, draw_notification
from ui.dashboard import draw_info_panel
from utils.fps import FPSCalculator
from utils.cooldown import CooldownManager
from utils.math_utils import calculate_distance, map_value


def main():
    window_name = "GestureDesk Controller"
    fullscreen = False

    # Initialize detector and helper utilities
    detector = HandDetector()
    fps_calc = FPSCalculator()
    
    # Instantiate cooldown managers for the discrete gestures
    media_cooldown = CooldownManager(settings.PLAY_PAUSE_COOLDOWN)
    screenshot_cooldown = CooldownManager(settings.SCREENSHOT_COOLDOWN)
    
    # Alert notification tracking variables
    notification_text = ""
    notification_start_time = 0.0
    
    # Initialize Video Capture from webcam device
    cap = cv2.VideoCapture(settings.WEBCAM_INDEX)
    cap.set(cv2.CAP_PROP_FRAME_WIDTH, settings.FRAME_WIDTH)
    cap.set(cv2.CAP_PROP_FRAME_HEIGHT, settings.FRAME_HEIGHT)

    # Create a resizable display window and start at the configured camera size.
    cv2.namedWindow(window_name, cv2.WINDOW_NORMAL)
    cv2.resizeWindow(window_name, settings.FRAME_WIDTH, settings.FRAME_HEIGHT)
    
    # Read active system initial volume and brightness for UI state
    curr_vol = get_volume()
    curr_bright = get_brightness()
    
    print("\n==============================================")
    print("   GestureDesk Controller active and running  ")
    print("   -> Focus the OpenCV Window                ")
    print("   -> Press 'f' to toggle fullscreen         ")
    print("   -> Press 'q' to release camera and exit   ")
    print("==============================================\n")
    
    while cap.isOpened():
        success, img = cap.read()
        if not success:
            print("Warning: Failed to fetch webcam frame. Retrying...")
            time.sleep(0.01)
            continue
            
        # Flip the image horizontally to act as a mirror
        img = cv2.flip(img, 1)
        
        # Calculate performance FPS
        fps_calc.update()
        fps = fps_calc.get_fps()
        
        # Hand tracking landmark solver
        img, results = detector.find_hands(img, draw=True)
        lm_list = detector.find_position(img)
        
        active_gesture = 'none'
        
        if lm_list:
            # 1. Pipeline step 1: Count Extended fingers
            finger_states = get_finger_state(lm_list)
            
            # 2. Pipeline step 2: Classify current active gesture based on finger states
            active_gesture = classify_gesture(lm_list, finger_states)
            
            # 3. Pipeline step 3: Dispatch actions to controllers
            if active_gesture == 'volume_pinch':
                # Thumb (4) to Index (8) Tip Euclidean distance
                dist = calculate_distance(lm_list[4][1:3], lm_list[8][1:3])
                curr_vol = map_value(dist, settings.PINCH_MIN_DIST, settings.PINCH_MAX_DIST, 0.0, 100.0)
                set_volume(curr_vol)
                
            elif active_gesture == 'brightness_pinch':
                # Thumb (4) to Middle (12) Tip Euclidean distance
                dist = calculate_distance(lm_list[4][1:3], lm_list[12][1:3])
                curr_bright = map_value(dist, settings.PINCH_MIN_DIST, settings.PINCH_MAX_DIST, 0.0, 100.0)
                set_brightness(curr_bright)
                
            elif active_gesture == 'play_pause':
                if media_cooldown.trigger():
                    toggle_play_pause()
                    notification_text = "PLAY / PAUSE"
                    notification_start_time = time.time()
                    
            elif active_gesture == 'screenshot':
                if screenshot_cooldown.trigger():
                    filepath = capture_screenshot()
                    if filepath:
                        basename = os.path.basename(filepath)
                        notification_text = f"SAVED: {basename}"
                    else:
                        notification_text = "SCREENSHOT CAPTURE FAILED"
                    notification_start_time = time.time()
                    
        # Apply GUI overlays
        draw_hud(img, active_gesture, fps)
        
        # Always draw progress slider controllers
        draw_volume_bar(img, curr_vol)
        draw_brightness_bar(img, curr_bright)
        
        # Draw temporary active alerts / toasts
        if notification_text:
            draw_notification(img, notification_text, notification_start_time)
            
        # Draw status monitor panel
        draw_info_panel(
            img, 
            curr_vol, 
            curr_bright, 
            media_cooldown.remaining_time(), 
            screenshot_cooldown.remaining_time()
        )
        
        # Show graphic output framework
        cv2.imshow(window_name, img)
        
        # Loop delay check for exit action key
        key = cv2.waitKey(1) & 0xFF
        if key == ord('q'):
            break
        if key == ord('f'):
            fullscreen = not fullscreen
            property_value = cv2.WINDOW_FULLSCREEN if fullscreen else cv2.WINDOW_NORMAL
            cv2.setWindowProperty(window_name, cv2.WND_PROP_FULLSCREEN, property_value)
            
    # Cleanup camera resource bindings and close windows
    cap.release()
    cv2.destroyAllWindows()
    print("Camera released. Exited safely.")

if __name__ == "__main__":
    main()
