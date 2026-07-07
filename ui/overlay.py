import cv2
import time

def draw_hud(img, active_gesture: str, fps: float):
    """
    Draws the system HUD status overlay (FPS and current gesture) on top of the frame.
    """
    h, w, _ = img.shape
    
    # 1. Semi-transparent header background bar
    # Draw dark overlay strip
    overlay = img.copy()
    cv2.rectangle(overlay, (0, 0), (w, 45), (20, 20, 20), -1)
    cv2.addWeighted(overlay, 0.6, img, 0.4, 0, img)

    # 2. Draw FPS (Top Left)
    fps_text = f"FPS: {fps:.1f}"
    cv2.putText(img, fps_text, (15, 28), cv2.FONT_HERSHEY_SIMPLEX, 0.60, (0, 255, 255), 2, cv2.LINE_AA)

    # 3. Draw Active Gesture (Top Right)
    gesture_display = {
        'none': "IDLE",
        'volume_pinch': "VOLUME PINCH",
        'brightness_pinch': "BRIGHTNESS PINCH",
        'play_pause': "PLAY / PAUSE (THUMBS UP)",
        'screenshot': "SCREENSHOT (PEACE SIGN)"
    }
    gesture_text = f"GESTURE: {gesture_display.get(active_gesture, active_gesture.upper())}"
    
    # Match color depending on active gesture
    color = (255, 255, 255)
    if 'pinch' in active_gesture:
        color = (0, 255, 0) if 'volume' in active_gesture else (255, 255, 0)
    elif active_gesture == 'play_pause':
        color = (0, 165, 255)
    elif active_gesture == 'screenshot':
        color = (238, 130, 238)

    cv2.putText(img, gesture_text, (w - 380, 28), cv2.FONT_HERSHEY_SIMPLEX, 0.60, color, 2, cv2.LINE_AA)


def draw_volume_bar(img, vol_percent: float):
    """
    Draws a vertical volume control UI slider on the left side of the frame.
    """
    h, w, _ = img.shape
    
    # Slider coordinates
    bar_x1, bar_y1 = 40, int(h * 0.25)
    bar_x2, bar_y2 = 65, int(h * 0.75)
    bar_height = bar_y2 - bar_y1

    # Draw border background (semi-transparent)
    cv2.rectangle(img, (bar_x1 - 2, bar_y1 - 2), (bar_x2 + 2, bar_y2 + 2), (50, 50, 50), 2, cv2.LINE_AA)
    
    # Calculate fill level
    fill_y = bar_y2 - int(bar_height * (vol_percent / 100.0))
    
    # Draw empty bar background
    cv2.rectangle(img, (bar_x1, bar_y1), (bar_x2, bar_y2), (30, 30, 30), -1)
    
    # Draw filled level (Vibrant Green)
    cv2.rectangle(img, (bar_x1, fill_y), (bar_x2, bar_y2), (0, 230, 0), -1)
    
    # Draw percentage text below the slider bar
    vol_text = f"VOL {int(vol_percent)}%"
    cv2.putText(img, vol_text, (bar_x1 - 10, bar_y2 + 25), cv2.FONT_HERSHEY_SIMPLEX, 0.5, (0, 230, 0), 2, cv2.LINE_AA)


def draw_brightness_bar(img, bright_percent: float):
    """
    Draws a vertical brightness control UI slider on the right side of the frame.
    """
    h, w, _ = img.shape
    
    # Slider coordinates
    bar_x1, bar_y1 = w - 65, int(h * 0.25)
    bar_x2, bar_y2 = w - 40, int(h * 0.75)
    bar_height = bar_y2 - bar_y1

    # Draw border background
    cv2.rectangle(img, (bar_x1 - 2, bar_y1 - 2), (bar_x2 + 2, bar_y2 + 2), (50, 50, 50), 2, cv2.LINE_AA)
    
    # Calculate fill level
    fill_y = bar_y2 - int(bar_height * (bright_percent / 100.0))
    
    # Draw empty bar background
    cv2.rectangle(img, (bar_x1, bar_y1), (bar_x2, bar_y2), (30, 30, 30), -1)
    
    # Draw filled level (Neon Yellow-cyan)
    cv2.rectangle(img, (bar_x1, fill_y), (bar_x2, bar_y2), (255, 230, 0), -1)
    
    # Draw percentage text below the slider bar
    bright_text = f"BRT {int(bright_percent)}%"
    cv2.putText(img, bright_text, (bar_x1 - 10, bar_y2 + 25), cv2.FONT_HERSHEY_SIMPLEX, 0.5, (255, 230, 0), 2, cv2.LINE_AA)


def draw_notification(img, text: str, start_time: float, duration: float = 2.0):
    """
    Displays a persistent graphical notification overlay in the center of the frame
    for a specified duration.
    """
    if time.time() - start_time > duration:
        return

    h, w, _ = img.shape
    
    # Text metrics
    font = cv2.FONT_HERSHEY_SIMPLEX
    scale = 0.7
    thickness = 2
    (text_w, text_h), baseline = cv2.getTextSize(text, font, scale, thickness)
    
    # Position in middle center
    cx, cy = w // 2, h // 2
    x1, y1 = cx - (text_w // 2) - 15, cy - (text_h // 2) - 15
    x2, y2 = cx + (text_w // 2) + 15, cy + (text_h // 2) + 15
    
    # Draw semi-transparent background box
    overlay = img.copy()
    cv2.rectangle(overlay, (x1, y1), (x2, y2), (20, 20, 20), -1)
    cv2.rectangle(overlay, (x1, y1), (x2, y2), (238, 130, 238), 2) # Light purple outline
    cv2.addWeighted(overlay, 0.7, img, 0.3, 0, img)
    
    # Draw text
    tx = cx - (text_w // 2)
    ty = cy + (text_h // 2) - 2
    cv2.putText(img, text, (tx, ty), font, scale, (238, 130, 238), thickness, cv2.LINE_AA)
