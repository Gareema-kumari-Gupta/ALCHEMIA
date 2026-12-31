"""Checks that the project's fire image asset loads with valid dimensions."""

import cv2
from pathlib import Path

# Get the project root directory.
PROJECT_ROOT = Path(__file__).resolve().parents[1]
FIRE_IMAGE_PATH = PROJECT_ROOT / "assets" / "images" / "fire.png"


def test_fire_image_loads():
    """Check whether the Fire image can be loaded."""

    image = cv2.imread(FIRE_IMAGE_PATH)

    assert image is not None


def test_fire_image_has_valid_dimensions():
    """Check whether the Fire image has a valid width and height."""

    image = cv2.imread(FIRE_IMAGE_PATH)

    assert image is not None

    height, width = image.shape[:2]

    assert width > 0
    assert height > 0
