"""Reusable smooth position-and-size transitions for visual elements."""

import math


class ElementTransition:
    """Interpolate an element sprite from an orbit point to its selected pose."""

    def __init__(self, start_center, start_size, end_center, end_size, duration=24):
        """Set start/end poses and the number of frames to interpolate over."""
        # Store immutable endpoints so every frame is calculated from the same
        # start/end values instead of accumulating rounding errors.
        self.start_center = start_center
        self.start_size = start_size
        self.end_center = end_center
        self.end_size = end_size
        self.duration = max(1, duration)
        self.frame = 0

    @property
    def finished(self):
        """Whether the full transition duration has elapsed."""
        return self.frame >= self.duration

    def next_pose(self):
        """Return center, size, and eased progress for the next frame."""
        # Advance by one so the final rendered frame lands exactly on the end
        # pose before ``finished`` becomes true.
        progress = min(1.0, (self.frame + 1) / self.duration)
        # Smoothstep starts and ends at zero velocity, avoiding abrupt motion.
        eased = progress * progress * (3.0 - 2.0 * progress)
        center = tuple(
            round(start + (end - start) * eased)
            for start, end in zip(self.start_center, self.end_center)
        )
        size = tuple(
            max(1, round(start + (end - start) * eased))
            for start, end in zip(self.start_size, self.end_size)
        )
        self.frame += 1
        return center, size, eased


def orbit_pose(center, orbit_radius, angle, sprite_size):
    """Calculate the center and size of one element at an orbit angle."""
    orbit_center = (
        center[0] + round(math.cos(angle) * orbit_radius),
        center[1] + round(math.sin(angle) * orbit_radius),
    )
    return orbit_center, sprite_size
