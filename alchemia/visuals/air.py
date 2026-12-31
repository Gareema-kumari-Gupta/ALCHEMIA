"""Load and alpha-composite the air artwork over camera frames."""

import cv2


class Air:
    """Transparent air-element artwork and its frame drawing operations."""

    def __init__(self, image_path):
        """Load a BGRA image from ``image_path`` or report invalid input."""

        # Load the Air image, including transparency.
        self.image = cv2.imread(
            image_path,
            cv2.IMREAD_UNCHANGED
        )

        # Check whether the image loaded successfully.
        if self.image is None:
            raise FileNotFoundError(
                f"Could not load Air image: {image_path}"
            )

        # Make sure the image has a transparency channel.
        if self.image.ndim != 3 or self.image.shape[2] != 4:
            raise ValueError("Air image must have 4 channels (BGRA).")

    def get_position(self, box_width, box_height, center_x, center_y):
        """Return a 1.5x box-sized image rectangle centered on the hand."""

        # Calculate Air's display size.
        air_width = int(box_width * 1.5)
        air_height = int(box_height * 1.5)

        # Make sure the dimensions are never zero.
        air_width = max(1, air_width)
        air_height = max(1, air_height)

        # Calculate Air's top-left position.
        air_x = center_x - air_width // 2
        air_y = center_y - air_height // 2

        # Return size and position.
        return air_width, air_height, air_x, air_y


    def resize(self, width, height):
        """Resize the source image to the requested pixel dimensions."""

        # Resize the original Air image.
        return cv2.resize(self.image, (width, height))

    
    def draw(self, frame, x, y, width, height, opacity=1.0):
        """Blend the image into ``frame``, clipping edges and honoring opacity."""

        # Resize Air to the required dimensions.
        air_resized = self.resize(width, height)

        # Find the visible boundaries inside the camera frame.
        x1 = max(0, x)
        y1 = max(0, y)

        x2 = min(frame.shape[1], x + width)
        y2 = min(frame.shape[0], y + height)

        # Check whether any part of Air is visible.
        if x1 >= x2 or y1 >= y2:
            return

        # Find which part of the Air image is visible.
        air_x1 = x1 - x
        air_y1 = y1 - y

        air_x2 = air_x1 + (x2 - x1)
        air_y2 = air_y1 + (y2 - y1)

        # Crop the visible part of Air.
        air_crop = air_resized[air_y1:air_y2, air_x1:air_x2]

        # Separate colour and transparency.
        air_bgr = air_crop[:, :, :3]
        air_alpha = air_crop[:, :, 3]

        # Convert transparency from 0–255 to 0–1.
        alpha = air_alpha.astype(float) / 255.0 * max(0.0, min(1.0, opacity))

        # Prepare transparency for all three colour channels.
        alpha = alpha[:, :, None]

        # Get the matching camera region.
        background = frame[y1:y2, x1:x2]

        # Blend Air with the camera.
        blended = (
            background * (1 - alpha) +
            air_bgr * alpha
        )

        # Put the blended result back into the camera frame.
        frame[y1:y2, x1:x2] = blended.astype("uint8")
