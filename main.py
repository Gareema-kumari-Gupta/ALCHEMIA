import cv2  # for camera and drawing tool kit
import math  # to calculate the position of thumb's landmark
import mediapipe as mp  # made the mediapipe library available in the code
from mediapipe.tasks.python.vision import (
    HandLandmarker,
    HandLandmarkerOptions,
    RunningMode,
)  # tells the mediapipeline how to work
from mediapipe.tasks.python.core.base_options import BaseOptions  # the model itself
from alchemia.gestures.hand_tracker import HandTracker

from alchemia.gestures.gesture_classifier import (
    distance,
    fist,
    point,
    claw,
    peace
)

tracker = HandTracker()

# 3. LOOP
while True:

    frame, hands = tracker.get_frame()

    if (hands):  # checks if hand is visible or not if yes it will execut the inside code if not then skip
        for hand in hands:

            # --- Gesture classification ---
            if fist(hand):
                gesture = "RESET"
                color = (125, 125, 125)
            elif point(hand):
                gesture = "AIR"
                color = (0, 255, 0)
            elif peace(hand):
                gesture = "WATER"
                color = (255, 0, 0)
            elif claw(hand):
                gesture = "FIRE"
                color = (0, 0, 255)
            else:
                gesture = "UNKNOWN"
                color = (0, 0, 0)

            cv2.putText(
                frame, gesture, (10, 30), cv2.FONT_HERSHEY_SIMPLEX, 1.0, color, 2
            )

            # --- JOB 2: Draw landmarks (21 times per hand) ---
            for i, landmark in enumerate(hand):
                x = int(landmark.x * frame.shape[1])
                y = int(landmark.y * frame.shape[0])
                cv2.circle(
                    frame, (x, y), 5, color, -1
                )  # All dots match the gesture color

    cv2.imshow("Hand Tracking", frame)  # to show the frame with the landmarks drawn on it
    if cv2.waitKey(1) & 0xFF == ord("q"):  # to check if the user pressed 'q' if yes loop will stop if not it will go on
        break

# 4. CLEANUP
tracker.cap.release()  # tells the code to sleep and let other apps use the camera
cv2.destroyAllWindows()  # closes all open cv window
