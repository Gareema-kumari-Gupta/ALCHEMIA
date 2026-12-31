
"""Integration checks for resizing and compositing element artwork."""

import cv2
import numpy as np


def test_fire_image_matches_camera_frame_dimensions():
    """Check whether the Fire image can match the camera frame size."""

    camera_frame = np.zeros((600, 800, 3), dtype=np.uint8)
    fire_image = np.zeros((2048, 2048, 3), dtype=np.uint8)

    fire_resized = cv2.resize(
        fire_image,
        (camera_frame.shape[1], camera_frame.shape[0])
    )

    assert fire_resized.shape == camera_frame.shape


def test_fire_image_can_be_displayed_over_camera_frame():
    """Check whether the Fire image can be blended with a camera frame."""

    camera_frame = np.zeros((600, 800, 3), dtype=np.uint8)
    fire_image = np.ones((600, 800, 3), dtype=np.uint8) * 255

    result = cv2.addWeighted(
        camera_frame, 1,
        fire_image, 0.5,
        0
    )

    assert result.shape == camera_frame.shape

