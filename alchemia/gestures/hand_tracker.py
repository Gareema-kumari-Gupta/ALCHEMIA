import cv2
import mediapipe as mp

from mediapipe.tasks.python.vision import (
    HandLandmarker,
    HandLandmarkerOptions,
    RunningMode
)
from mediapipe.tasks.python.core.base_options import BaseOptions

class HandTracker:

    def __init__(self):

        # MediaPipe setup
        options = HandLandmarkerOptions(
            base_options=BaseOptions(
                model_asset_path="assets/models/hand_landmarker.task"
            ),
            running_mode=RunningMode.VIDEO,
            num_hands=1,
        )

        self.detector = HandLandmarker.create_from_options(options)

        # Webcam setup
        self.cap = cv2.VideoCapture(0)
        self.frame_count = 0

    def get_frame(self):
        ret, frame = self.cap.read()

        if not ret:
            return None, None

        frame = cv2.flip(frame, 1)
        rgb_frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)

        mp_image = mp.Image(
            image_format=mp.ImageFormat.SRGB,
            data=rgb_frame
        )

        results = self.detector.detect_for_video(
            mp_image, self.frame_count * 33
        )

        self.frame_count += 1

        return frame, results.hand_landmarks

    def close(self):
        self.cap.release()
        self.detector.close()