import screen_brightness_control as sbc

def set_brightness(percentage: float):
    """
    Sets the primary display brightness to a percentage between 0.0 and 100.0.
    """
    try:
        # Clamp value between 0.0 and 100.0
        val = int(max(0.0, min(100.0, percentage)))
        sbc.set_brightness(val)
    except Exception:
        pass

def get_brightness() -> float:
    """
    Returns the current primary display brightness as a percentage between 0.0 and 100.0.
    """
    try:
        levels = sbc.get_brightness()
        if levels:
            # Returns a list, take the first monitor's level
            return float(levels[0])
    except Exception:
        return 50.0 # Default fallback
    return 50.0
