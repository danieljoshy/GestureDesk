import unittest
from unittest.mock import patch
import time

from utils.math_utils import calculate_distance, map_value
from utils.cooldown import CooldownManager
from gestures.finger_counter import get_finger_state
from gestures.gesture_classifier import classify_gesture

class TestGestureDeskLogic(unittest.TestCase):

    # 1. Test Math Utilities
    def test_calculate_distance(self):
        # A simple Cartesian 3-4-5 triangle
        self.assertAlmostEqual(calculate_distance((0, 0), (3, 4)), 5.0)
        self.assertAlmostEqual(calculate_distance((10, 10), (10, 20)), 10.0)

    def test_map_value(self):
        # Test values within bounds
        self.assertEqual(map_value(50, 0, 100, 0, 10), 5.0)
        # Test clamping minimum
        self.assertEqual(map_value(-10, 0, 100, 0, 10), 0.0)
        # Test clamping maximum
        self.assertEqual(map_value(150, 0, 100, 0, 10), 10.0)
        # Reverse mapping range
        self.assertEqual(map_value(50, 0, 100, 10, 0), 5.0)
        # Custom edge cases (max equals min)
        self.assertEqual(map_value(50, 10, 10, 0, 100), 0.0)

    # 2. Test Cooldown Manager
    def test_cooldown_manager(self):
        manager = CooldownManager(duration=2.0)
        
        # Mock time.time to control the flow
        with patch('time.time') as mock_time:
            # Thread safety start at epoch 0
            mock_time.return_value = 100.0
            
            # First trigger should succeed
            self.assertTrue(manager.trigger())
            # Subsequent immediate trigger should fail
            self.assertFalse(manager.trigger())
            self.assertTrue(manager.is_cooling_down())
            self.assertAlmostEqual(manager.remaining_time(), 2.0)
            
            # Advance time by 1.0 second (still within cooldown)
            mock_time.return_value = 101.0
            self.assertFalse(manager.trigger())
            self.assertTrue(manager.is_cooling_down())
            self.assertAlmostEqual(manager.remaining_time(), 1.0)
            
            # Advance time by 2.1 seconds (cooldown elapsed)
            mock_time.return_value = 102.1
            self.assertFalse(manager.is_cooling_down())
            self.assertAlmostEqual(manager.remaining_time(), 0.0)
            # Should be able to trigger again
            self.assertTrue(manager.trigger())

    # 3. Test Finger Counter (Hand-Agnostic)
    def test_finger_counter_all_extended(self):
        # A mocked set of coordinates representing an open hand facing camera
        # The scale doesn't strictly matter as long as relative positions are sound.
        # We need 21 landmarks: [id, x, y]
        # x coordinates map from left to right, y coords up coordinates (smaller value is higher)
        lm_list = [
            [0, 100, 400], # wrist
            [1, 60, 360], [2, 40, 320], [3, 30, 290], [4, 20, 260],   # Thumb (going far left)
            [5, 80, 250], [6, 80, 210], [7, 80, 180], [8, 80, 150],   # Index (Tip 8 higher than PIP 6)
            [9, 100, 240], [10, 100, 200], [11, 100, 170], [12, 100, 140], # Middle (Tip 12 higher than PIP 10)
            [13, 120, 250], [14, 120, 215], [15, 120, 190], [16, 120, 160], # Ring (Tip 16 higher than PIP 14)
            [17, 140, 260], [18, 140, 230], [19, 140, 210], [20, 140, 190]  # Pinky (Tip 20 higher than PIP 18)
        ]
        
        # Verify: Index, Middle, Ring, Pinky are open.
        # Let's check Thumb logic:
        # Distance (4 to 17): calculate_distance( (20,260), (140,260) ) = 120.0
        # Distance (3 to 17): calculate_distance( (30,290), (140,260) ) = sqrt(110^2 + 30^2) = 114.0
        # 120.0 > 114.0 => Thumb is Open!
        states = get_finger_state(lm_list)
        self.assertEqual(states, [True, True, True, True, True])

    def test_finger_counter_all_folded(self):
        # A mocked set of coordinates representing a closed fist
        # y coordinates of tips are lower (larger values) than PIP joints
        lm_list = [
            [0, 100, 400], # wrist
            [1, 60, 360], [2, 40, 320], [3, 50, 300], [4, 65, 300],   # Thumb folded across the palm (closer to pinky base)
            # Tip 8 (y=210) is lower on screen/larger Y than PIP 6 (y=180)
            [5, 80, 220], [6, 80, 180], [7, 80, 190], [8, 80, 210],   
            [9, 100, 220], [10, 100, 180], [11, 100, 190], [12, 100, 210], 
            [13, 120, 220], [14, 120, 180], [15, 120, 190], [16, 120, 210], 
            [17, 140, 220], [18, 140, 180], [19, 140, 190], [20, 140, 210]  
        ]
        
        # Verify: Index, Middle, Ring, Pinky are folded.
        # Let's check Thumb logic:
        # Distance (4 to 17): calculate_distance( (65,300), (140,220) ) = sqrt(75^2 + 80^2) = 109.6
        # Distance (3 to 17): calculate_distance( (50,300), (140,220) ) = sqrt(90^2 + 80^2) = 120.4
        # 109.6 < 120.4 => Thumb is Closed!
        states = get_finger_state(lm_list)
        self.assertEqual(states, [False, False, False, False, False])

    # 4. Test Gesture Classifier
    def test_classify_thumbs_up(self):
        # Finger states: [Thumb, Index, Middle, Ring, Pinky]
        states = [True, False, False, False, False]
        # Landmarks list length >= 21
        lm_list = [[i, 0, 0] for i in range(21)]
        gesture = classify_gesture(lm_list, states)
        self.assertEqual(gesture, 'play_pause')

    def test_classify_peace_sign(self):
        # Finger states: [Thumb, Index, Middle, Ring, Pinky] Index and Middle Open, others closed (Thumb can be False or True)
        states = [False, True, True, False, False]
        lm_list = [[i, 0, 0] for i in range(21)]
        gesture = classify_gesture(lm_list, states)
        self.assertEqual(gesture, 'screenshot')

    def test_classify_volume_pinch(self):
        # Finger states: Middle/Ring/Pinky extended selects Volume mode.
        states = [False, False, True, True, True]
        
        # Landmark distance no longer decides whether the continuous gesture exists.
        lm_list = [[i, 0, 0] for i in range(21)]
        lm_list[4] = [4, 100, 100] # Thumb Tip
        lm_list[8] = [8, 300, 100] # Index Tip far from thumb
        lm_list[12] = [12, 100, 200] # Middle Tip
        
        gesture = classify_gesture(lm_list, states)
        self.assertEqual(gesture, 'volume_pinch')

    def test_classify_brightness_pinch(self):
        # Finger states: Index, Ring, Pinky extended selects Brightness mode.
        states = [False, True, False, True, True]
        
        # Landmark distance no longer decides whether the continuous gesture exists.
        lm_list = [[i, 0, 0] for i in range(21)]
        lm_list[4] = [4, 100, 100] # Thumb Tip
        lm_list[8] = [8, 100, 200] # Index Tip
        lm_list[12] = [12, 300, 100] # Middle Tip far from thumb
        
        gesture = classify_gesture(lm_list, states)
        self.assertEqual(gesture, 'brightness_pinch')

    def test_classify_open_hand_as_none(self):
        states = [True, True, True, True, True]
        lm_list = [[i, 0, 0] for i in range(21)]

        gesture = classify_gesture(lm_list, states)
        self.assertEqual(gesture, 'none')

if __name__ == '__main__':
    unittest.main()
