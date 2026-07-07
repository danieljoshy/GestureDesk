from utils.math_utils import calculate_distance

def classify_gesture(lm_list: list, finger_states: list) -> str:
    """
    Classifies the current hand gesture based on finger states and landmark distances.
    Assumes finger_states is [Thumb, Index, Middle, Ring, Pinky] from finger_counter.
    
    Gestures:
      - 'volume_pinch': Thumb + Index Tips close (< 40 px) and Middle, Ring, Pinky open.
      - 'brightness_pinch': Thumb + Middle Tips close (< 40 px) and Index, Ring, Pinky open.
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

    # Get landmarks
    # Thumb Tip (4), Index Tip (8), Middle Tip (12)
    thumb_tip = lm_list[4][1:3]
    index_tip = lm_list[8][1:3]
    middle_tip = lm_list[12][1:3]

    # Calculate tip-to-tip distances
    dist_thumb_index = calculate_distance(thumb_tip, index_tip)
    dist_thumb_middle = calculate_distance(thumb_tip, middle_tip)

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
    # Thumb and Index tips are close.
    # To prevent confusion with a closed fist or peace sign, we verify:
    # - Middle, Ring, and Pinky are extended (Open)
    # - Distance between Thumb and Index is within pinch thresholds
    if dist_thumb_index < 42.0 and finger_states[2] and finger_states[3] and finger_states[4]:
        return 'volume_pinch'

    # 4. Brightness Pinch (Thumb + Middle)
    # Thumb and Middle tips are close.
    # - Index, Ring, and Pinky are extended (Open)
    # - Distance between Thumb and Middle is within pinch thresholds
    if dist_thumb_middle < 42.0 and finger_states[1] and finger_states[3] and finger_states[4]:
        return 'brightness_pinch'

    return 'none'
