import cv2
import mediapipe as mp
from pynput.keyboard import Key, KeyCode, Controller

keyboard = Controller()
cap = cv2.VideoCapture(0)

width = int(cap.get(cv2.CAP_PROP_FRAME_WIDTH))
height = int(cap.get(cv2.CAP_PROP_FRAME_HEIGHT))

mp_hands = mp.solutions.hands
mp_drawing = mp.solutions.drawing_utils
hands = mp_hands.Hands(min_detection_confidence = 0.8, min_tracking_confidence = 0.5)

tip_ids = [4, 8, 12, 16, 20]

state = None

def count_fingers(image, hand_landmarks, hand_no=0):

    global state

    if not hand_landmarks:
        return 0

    landmarks = hand_landmarks[hand_no].landmarks

    fingers = []

    for lm_index in tip_ids:
        finger_tip_y = landmarks[lm_index].y
        finger_bottom_y = landmarks[lm_index-2].y
        if lm_index != 4:
            if finger_tip_y < finger_bottom_y:
                fingers.append(1)
            else:
                fingers.append(0)
    total_fingers = fingers.count(1)

    if total_fingers == 4:
        state = "Play"
    if total_fingers == 0 and state == "Play":
        state = "Pause"
        keyboard.press(KeyCode.from_char("k"))
        keyboard.release(KeyCode.from_char("k"))

