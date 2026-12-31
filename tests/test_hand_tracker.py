
"""Checks safe behavior when a webcam cannot provide a frame."""

import numpy as np

from alchemia.gestures.hand_tracker import HandTracker


def test_tracker_returns_none_when_camera_fails():
    """Check what happens when the camera cannot capture a frame."""

    tracker = HandTracker.__new__(HandTracker)

    class FakeCamera:
        def read(self):
            return False, None

    tracker.cap = FakeCamera()

    frame, hands = tracker.get_frame()

    assert frame is None
    assert hands is None
