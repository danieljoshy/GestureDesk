def classify_gesture(lm_list: list, finger_states: list) -> str:
    """
    Classifies the current hand gesture based on finger states.
    Assumes finger_states is [Thumb, Index, Middle, Ring, Pinky] from finger_counter.
    
    Gestures:
      - 'volume_pinch': Index closed, Middle, Ring, and Pinky open.
      - 'brightness_pinch': Middle closed, Index, Ring, and Pinky open.
      - 'play_pause': Thumbs Up (Thumb open, others closed).
      - 'screenshot': Peace Sign (Index and Middle open, Ring and Pinky closed).
      
    Args:
        lm_list: List of landmarks [[id, x, y], ...]
        finger_states: Boolean list [Thumb, Index, Middle, Ring, Pinky]
        
    Returns:
        String name of the detected gesture, or 'none'.
    """
    if len(lm_list) < 21:
        return 'none'

    # 1. Thumbs Up (Play/Pause)
    # Thumb: Open (True), others: Closed (False)
    if finger_states[0] and not any(finger_states[1:]):
        return 'play_pause'

    # 2. Peace Sign (Screenshot)
    # Index: Open, Middle: Open, Ring: Closed, Pinky: Closed
    # (Thumb can be Open or Closed to allow user flexibility)
    if finger_states[1] and finger_states[2] and not finger_states[3] and not finger_states[4]:
        return 'screenshot'

    # 3. Volume Pinch (Thumb + Index)
    # Index closed with Middle, Ring, and Pinky open selects volume mode.
    # app.py maps the live Thumb-to-Index distance to the actual volume value.
    if not finger_states[1] and finger_states[2] and finger_states[3] and finger_states[4]:
        return 'volume_pinch'

    # 4. Brightness Pinch (Thumb + Middle)
    # Middle closed with Index, Ring, and Pinky open selects brightness mode.
    # app.py maps the live Thumb-to-Middle distance to the actual brightness value.
    if finger_states[1] and not finger_states[2] and finger_states[3] and finger_states[4]:
        return 'brightness_pinch'

    return 'none'
