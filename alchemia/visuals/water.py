"""Load and alpha-composite the water artwork over camera frames."""

import cv2


class Water:
    """Transparent water-element artwork and its frame drawing operations."""

    def __init__(self, image_path):
        """Load a BGRA image from ``image_path`` or report invalid input."""

        # Load the Water image, including transparency.
        self.image = cv2.imread(
            image_path,
            cv2.IMREAD_UNCHANGED
        )

        # Check whether the image loaded successfully.
        if self.image is None:
            raise FileNotFoundError(
                f"Could not load Water image: {image_path}"
            )

        # Make sure the image has transparency.
        if self.image.ndim != 3 or self.image.shape[2] != 4:
            raise ValueError("Water image must have 4 channels (BGRA).")

    
    def get_position(self, box_width, box_height, center_x, center_y):
        """Return a 1.5x box-sized image rectangle centered on the hand."""

        # Calculate Water's display size.
        water_width = int(box_width * 1.5)
        water_height = int(box_height * 1.5)

        # Make sure the dimensions are never zero.
        water_width = max(1, water_width)
        water_height = max(1, water_height)

        # Calculate Water's top-left position.
        water_x = center_x - water_width // 2
        water_y = center_y - water_height // 2

        # Return size and position.
        return water_width, water_height, water_x, water_y

    
    def resize(self, width, height):
        """Resize the source image to the requested pixel dimensions."""

        # Resize the original Water image.
        return cv2.resize(self.image, (width, height))

    
    def draw(self, frame, x, y, width, height, opacity=1.0):
        """Blend the image into ``frame``, clipping edges and honoring opacity."""

        # Resize Water to the required dimensions.
        water_resized = self.resize(width, height)

        # Find the visible boundaries inside the camera frame.
        x1 = max(0, x)
        y1 = max(0, y)

        x2 = min(frame.shape[1], x + width)
        y2 = min(frame.shape[0], y + height)

        # Check whether any part of Water is visible.
        if x1 >= x2 or y1 >= y2:
            return

        # Find which part of the Water image is visible.
        water_x1 = x1 - x
        water_y1 = y1 - y

        water_x2 = water_x1 + (x2 - x1)
        water_y2 = water_y1 + (y2 - y1)

        # Crop the visible part of Water.
        water_crop = water_resized[water_y1:water_y2, water_x1:water_x2]

        # Separate colour and transparency.
        water_bgr = water_crop[:, :, :3]
        water_alpha = water_crop[:, :, 3]

        # Convert transparency from 0–255 to 0–1.
        alpha = water_alpha.astype(float) / 255.0 * max(0.0, min(1.0, opacity))

        # Prepare transparency for blending all three colour channels.
        alpha = alpha[:, :, None]

        # Get the matching camera region.
        background = frame[y1:y2, x1:x2]

        # Blend Water with the camera.
        blended = (
            background * (1 - alpha) +
            water_bgr * alpha
        )

        # Put the blended result back into the camera frame.
        frame[y1:y2, x1:x2] = blended.astype("uint8")
