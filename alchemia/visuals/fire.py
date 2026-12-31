
"""Load, animate, and alpha-composite the fire artwork."""

import math
import cv2


class Fire:
    """Transparent fire artwork with a smooth size-flicker helper."""

    def __init__(self, image_path):
        """Load a BGRA fire image and initialize its animation counter."""

        # Load the Fire image, including its transparency.
        self.image = cv2.imread(
            image_path,
            cv2.IMREAD_UNCHANGED
        )

        # Check whether the image loaded successfully.
        if self.image is None:
            raise FileNotFoundError(
                f"Could not load Fire image: {image_path}"
            )

        # Make sure the image has a transparency channel.
        if self.image.ndim != 3 or self.image.shape[2] != 4:
            raise ValueError("Fire image must have 4 channels (BGRA).")

        # Keep track of the animation frame.
        self.animation_frame = 0

    def get_flicker_scale(self):
        """Return a smoothly oscillating multiplier for fire size."""

        # Calculate a smooth animation value.
        flicker = math.sin(self.animation_frame * 0.1)

        # Return the changing size multiplier.
        return 1 + flicker * 0.112

    def get_position(self, box_width, box_height, center_x, center_y):
        """Return the flickering 1.5x box-sized image rectangle."""

        # Calculate Fire's original size.
        fire_width = int(box_width * 1.5)
        fire_height = int(box_height * 1.5)

        # Apply the flickering effect.
        flicker_scale = self.get_flicker_scale()

        fire_width = max(1, int(fire_width * flicker_scale))
        fire_height = max(1, int(fire_height * flicker_scale))

        # Calculate Fire's top-left position.
        fire_x = center_x - fire_width // 2
        fire_y = center_y - fire_height // 2

        # Return all four values.
        return fire_width, fire_height, fire_x, fire_y

    def resize(self, width, height):
        """Resize the source image to the requested pixel dimensions."""

        # Resize the original Fire image.
        return cv2.resize(self.image, (width, height))

    def draw(self, frame, x, y, width, height, opacity=1.0):
        """Blend the image into ``frame``, clipping edges and honoring opacity."""

        # Resize Fire to the required dimensions.
        fire_resized = self.resize(width, height)

        # Find the visible boundaries inside the camera frame.
        x1 = max(0, x)
        y1 = max(0, y)

        x2 = min(frame.shape[1], x + width)
        y2 = min(frame.shape[0], y + height)

        # Check whether any part of Fire is visible.
        if x1 >= x2 or y1 >= y2:
            return

        # Find which part of the Fire image is visible.
        fire_x1 = x1 - x
        fire_y1 = y1 - y

        fire_x2 = fire_x1 + (x2 - x1)
        fire_y2 = fire_y1 + (y2 - y1)

        # Crop the visible part of Fire.
        fire_crop = fire_resized[fire_y1:fire_y2, fire_x1:fire_x2]

        # Separate colour and transparency.
        fire_bgr = fire_crop[:, :, :3]
        fire_alpha = fire_crop[:, :, 3]

        # Convert transparency from 0–255 to 0–1.
        alpha = fire_alpha.astype(float) / 255.0 * max(0.0, min(1.0, opacity))

        # Prepare transparency for blending all three colour channels.
        alpha = alpha[:, :, None]

        # Get the matching camera region.
        background = frame[y1:y2, x1:x2]

        # Blend Fire with the camera.
        blended = (
            background * (1 - alpha) +
            fire_bgr * alpha
        )

        # Put the blended result back into the camera frame.
        frame[y1:y2, x1:x2] = blended.astype("uint8")
