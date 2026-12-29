
import cv2
import os


# Get the project root directory.
PROJECT_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

FIRE_IMAGE_PATH = os.path.join(
    PROJECT_ROOT, "assets", "images", "fire.jpg"
)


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
