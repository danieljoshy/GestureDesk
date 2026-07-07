import os
from datetime import datetime
import pyautogui

def capture_screenshot() -> str:
    """
    Captures a full screen screenshot and saves it as a PNG inside the 
    'screenshots/' folder in the repository root directory.
    
    Returns:
        The file path to the saved screenshot, or empty string on failure.
    """
    try:
        # Create directories if they do not exist
        os.makedirs('screenshots', exist_ok=True)
        # Generate filename with timestamp
        timestamp = datetime.now().strftime('%Y%d%m_%H%M%S')
        filepath = os.path.join('screenshots', f'screenshot_{timestamp}.png')
        
        # Capture and save using PyAutoGUI
        screenshot = pyautogui.screenshot()
        screenshot.save(filepath)
        return filepath
    except Exception:
        return ""
