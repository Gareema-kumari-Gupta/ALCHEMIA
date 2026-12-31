
"""Unit checks for image resizing and basic frame blending."""

import cv2
import numpy as np


def test_image_can_be_resized():
    """Check whether an image can be resized to the camera dimensions."""

    image = np.zeros((2048, 2048, 3), dtype=np.uint8)

    resized_image = cv2.resize(image, (800, 600))

    assert resized_image.shape == (600, 800, 3)


def test_images_can_be_blended():
    """Check whether two images can be blended together."""

    camera_frame = np.zeros((600, 800, 3), dtype=np.uint8)
    fire_image = np.ones((600, 800, 3), dtype=np.uint8) * 255

    blended_image = cv2.addWeighted(
        camera_frame, 1,
        fire_image, 0.5,
        0
    )

    assert blended_image.shape == (600, 800, 3)
    assert blended_image is not None
