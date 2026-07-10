import cv2

def draw_info_panel(img, volume_level: float, brightness_level: float,
                    play_pause_cooldown: float, screenshot_cooldown: float):
    """
    Draws a dashboard developer panel in the bottom right corner showing active values
    and remaining cooldown timers.
    """
    h, w, _ = img.shape
    
    # Define box coordinates
    box_w, box_h = 1280, 720
    x1, y1 = w - box_w - 15, h - box_h - 15
    x2, y2 = w - 15, h - 15

    # Draw semi-transparent background card
    overlay = img.copy()
    cv2.rectangle(overlay, (x1, y1), (x2, y2), (15, 15, 15), -1)
    cv2.rectangle(overlay, (x1, y1), (x2, y2), (100, 100, 100), 1, cv2.LINE_AA)
    cv2.addWeighted(overlay, 0.75, img, 0.25, 0, img)

    # Output details
    font = cv2.FONT_HERSHEY_SIMPLEX
    scale = 0.40
    thickness = 1
    color_text = (220, 220, 220)
    dy = 20

    # Line 1: System Info
    cv2.putText(img, "GESTURED_DESK MONITOR PANEL", (x1 + 10, y1 + 18), font, scale, (0, 191, 255), 1, cv2.LINE_AA)
    # Line 2: Volume Status
    cv2.putText(img, f"System Volume: {int(volume_level)}%", (x1 + 10, y1 + 18 + dy), font, scale, color_text, thickness, cv2.LINE_AA)
    # Line 3: Brightness Status
    cv2.putText(img, f"System Brightness: {int(brightness_level)}%", (x1 + 10, y1 + 18 + dy * 2), font, scale, color_text, thickness, cv2.LINE_AA)

    # Line 4: Cooldowns status
    pp_cd_txt = f"{play_pause_cooldown:.1f}s" if play_pause_cooldown > 0 else "Ready"
    ss_cd_txt = f"{screenshot_cooldown:.1f}s" if screenshot_cooldown > 0 else "Ready"
    
    pp_color = (0, 0, 255) if play_pause_cooldown > 0 else (0, 255, 0)
    ss_color = (0, 0, 255) if screenshot_cooldown > 0 else (0, 255, 0)

    cv2.putText(img, "Cooldowns: ", (x1 + 10, y1 + 18 + dy * 3), font, scale, color_text, thickness, cv2.LINE_AA)
    
    # Play/Pause Timer
    cv2.putText(img, f"P/P:", (x1 + 95, y1 + 18 + dy * 3), font, scale, color_text, thickness, cv2.LINE_AA)
    cv2.putText(img, pp_cd_txt, (x1 + 130, y1 + 18 + dy * 3), font, scale, pp_color, 1, cv2.LINE_AA)
    
    # Screenshot Timer
    cv2.putText(img, f"S/S:", (x1 + 175, y1 + 18 + dy * 3), font, scale, color_text, thickness, cv2.LINE_AA)
    cv2.putText(img, ss_cd_txt, (x1 + 205, y1 + 18 + dy * 3), font, scale, ss_color, 1, cv2.LINE_AA)
