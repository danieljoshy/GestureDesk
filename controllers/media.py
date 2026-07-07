import pyautogui

def toggle_play_pause():
    """
    Simulates a hardware play/pause media key press via PyAutoGUI.
    """
    try:
        pyautogui.press('playpause')
    except Exception:
        pass
