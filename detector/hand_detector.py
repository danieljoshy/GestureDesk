import cv2
import mediapipe as mp
from config import settings

class HandDetector:
    def __init__(self, 
                 mode: bool = False, 
                 max_hands: int = settings.MAX_NUM_HANDS, 
                 detection_conf: float = settings.MIN_DETECTION_CONFIDENCE, 
                 tracking_conf: float = settings.MIN_TRACKING_CONFIDENCE):
        """
        Initializes MediaPipe Hands detector.
        """
        self.mp_hands = mp.solutions.hands
        self.hands = self.mp_hands.Hands(
            static_image_mode=mode,
            max_num_hands=max_hands,
            min_detection_confidence=detection_conf,
            min_tracking_confidence=tracking_conf
        )
        self.mp_draw = mp.solutions.drawing_utils
        self.results = None

    def find_hands(self, img, draw: bool = True):
        """
        Processes an image frame to find hands. 
        Returns the processed image and the results object.
        """
        img_rgb = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)
        self.results = self.hands.process(img_rgb)
        
        if self.results.multi_hand_landmarks and draw:
            for hand_lms in self.results.multi_hand_landmarks:
                self.mp_draw.draw_landmarks(
                    img, hand_lms, self.mp_hands.HAND_CONNECTIONS
                )
        return img, self.results

    def find_position(self, img, hand_idx: int = 0) -> list:
        """
        Extracts landmark coordinates for a single hand.
        Returns a list of landmarks: [[id, x, y], ...]
        where x, y are integer pixel coordinates on the image frame.
        """
        lm_list = []
        if self.results and self.results.multi_hand_landmarks:
            if hand_idx < len(self.results.multi_hand_landmarks):
                my_hand = self.results.multi_hand_landmarks[hand_idx]
                h, w, _ = img.shape
                for id, lm in enumerate(my_hand.landmark):
                    cx, cy = int(lm.x * w), int(lm.y * h)
                    lm_list.append([id, cx, cy])
        return lm_list
