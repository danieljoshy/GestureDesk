from utils.math_utils import calculate_distance

def get_finger_state(lm_list: list) -> list:
    """
    Analyzes hand landmarks and returns the state (Open=True / Closed=False) 
    for each of the 5 fingers in a list: [Thumb, Index, Middle, Ring, Pinky]
    
    Compatible with EITHER hand without checking hand handedness (Left/Right).
    
    Args:
        lm_list: A list of hand landmarks [[id, x, y], ...] from hand_detector.py
        
    Returns:
        List of 5 booleans representing the state of each finger.
    """
    if len(lm_list) < 21:
        return [False, False, False, False, False]

    # Finger tip landmark IDs
    tip_ids = [4, 8, 12, 16, 20]
    finger_states = [False] * 5

    # 1. Thumb State (Hand-Agnostic check)
    # We compare the distance from the Thumb Tip (4) to the Pinky MCP (17)
    # against the distance from the Thumb Joint (3) to the Pinky MCP (17).
    # If the tip is farther from the pinky base than the joint, it's extended.
    dist_tip_pinky = calculate_distance(lm_list[4][1:3], lm_list[17][1:3])
    dist_joint_pinky = calculate_distance(lm_list[3][1:3], lm_list[17][1:3])
    finger_states[0] = dist_tip_pinky > dist_joint_pinky

    # 2. Other 4 Fingers (Index, Middle, Ring, Pinky)
    # Simply check if the tip is higher on screen (smaller y-value) than the PIP joint (tip_id - 2).
    # MediaPipe y-axis points downwards, so smaller Y means higher up.
    for i in range(1, 5):
        tip_id = tip_ids[i]
        pip_id = tip_id - 2
        # If tip Y is higher (smaller value) than PIP Y, finger is extended (Open)
        finger_states[i] = lm_list[tip_id][2] < lm_list[pip_id][2]

    return finger_states
