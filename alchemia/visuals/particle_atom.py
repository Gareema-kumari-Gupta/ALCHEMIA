"""Compact, animated particle atoms used for the reset/orbit display."""

import math
import random

import cv2


class ParticleAtom:
    """Draw a dense element-colored core with a small moving particle halo."""

    def __init__(self, color, seed, particle_count=72):
        self.color = color  # OpenCV BGR color for this element's particles.
        rng = random.Random(seed)
        self.particles = []
        for index in range(particle_count):
            # Most particles stay close to the nucleus; a smaller group forms
            # the gently scattered outer cloud.
            scattered = index >= int(particle_count * 0.72)
            angle = rng.uniform(0, math.tau)
            distance = rng.uniform(0.28, 0.48) if scattered else min(0.42, rng.expovariate(5.5))
            speed = rng.uniform(0.55, 1.35) * (1 if index % 2 else -1)
            # Chunkier dots stay legible over a live camera image, including
            # the smaller scattered particles.
            radius = rng.choice((3, 3, 4, 5)) if not scattered else rng.choice((2, 3, 4))
            self.particles.append((angle, distance, speed, radius, scattered))

    def draw(self, frame, center, size, frame_index, opacity=1.0):
        """Render one atom; ``size`` is its restrained outer-cloud diameter."""
        opacity = max(0.0, min(1.0, opacity))
        if opacity <= 0:
            return

        radius = max(10, size // 2)
        # A soft glow and a concentrated nucleus make the center visually
        # dominant while still leaving the moving particles visible.
        glow = tuple(min(255, int(channel * 0.30 * opacity)) for channel in self.color)
        nucleus = tuple(min(255, int(channel * opacity)) for channel in self.color)
        cv2.circle(frame, center, max(4, radius // 3), glow, -1, cv2.LINE_AA)
        cv2.circle(frame, center, max(4, radius // 6), nucleus, -1, cv2.LINE_AA)

        for angle, distance, speed, dot_radius, scattered in self.particles:
            # Outer particles travel around a short orbit; the dense core
            # particles make smaller local motions and never drift far away.
            phase = angle + frame_index * 0.035 * speed
            radial_breath = 1.0 + 0.10 * math.sin(frame_index * 0.07 + angle)
            particle_radius = int(radius * distance * radial_breath)
            x = center[0] + int(math.cos(phase) * particle_radius)
            y = center[1] + int(math.sin(phase) * particle_radius)
            brightness = 0.78 if scattered else 1.0
            color = tuple(min(255, int(channel * brightness * opacity)) for channel in self.color)
            cv2.circle(frame, (x, y), dot_radius, color, -1, cv2.LINE_AA)
