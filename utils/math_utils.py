import math

def calculate_distance(p1: tuple, p2: tuple) -> float:
    """
    Calculates the Euclidean distance between two 2D points (x, y).
    """
    return math.hypot(p1[0] - p2[0], p1[1] - p2[1])

def map_value(val: float, from_min: float, from_max: float, to_min: float, to_max: float) -> float:
    """
    Linearly maps a value from one range to another, clipping the output limits.
    """
    if from_max == from_min:
        return to_min
    
    # Calculate interpolation ratio
    percentage = (val - from_min) / (from_max - from_min)
    percentage = max(0.0, min(1.0, percentage)) # Clamp percentage inside [0.0, 1.0]

    # Map to output range
    mapped = to_min + percentage * (to_max - to_min)
    return mapped
