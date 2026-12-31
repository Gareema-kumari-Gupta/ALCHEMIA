"""Compact, animated particle atoms used for the reset/orbit display."""

import math
import random

import cv2
import numpy as np


class ParticleImage:
    """Draw a source PNG as a lively cloud of particles instead of pixels."""

    def __init__(self, image, seed=7, particle_count=650, palette=None):
        """Sample visible PNG pixels; optionally recolor them through a palette."""
        # Downsample before choosing points so loading stays fast for large art.
        sampled_image = cv2.resize(image, (100, 100), interpolation=cv2.INTER_AREA)
        if sampled_image.shape[2] == 4:
            visible = np.argwhere(sampled_image[:, :, 3] > 40)
        else:
            visible = np.argwhere(np.any(sampled_image[:, :, :3] > 0, axis=2))
        if len(visible) == 0:
            raise ValueError("Particle image must contain visible pixels")

        rng = random.Random(seed)
        points = rng.sample(list(map(tuple, visible)), min(particle_count, len(visible)))
        self.particles = []
        for y, x in points:
            color = tuple(int(channel) for channel in sampled_image[y, x, :3])
            if palette:
                # Blend through palette stops from the top of the silhouette
                # to the bottom, giving water a white-to-blue color flow.
                position = (y / 99) * (len(palette) - 1)
                stop = min(int(position), len(palette) - 2)
                blend = position - stop
                color = tuple(
                    int(palette[stop][channel] * (1 - blend) + palette[stop + 1][channel] * blend)
                    for channel in range(3)
                )
            self.particles.append(
                (x / 99 - 0.5, y / 99 - 0.5, color, rng.uniform(0, math.tau),
                 rng.uniform(0.6, 1.5), rng.choice((2, 2, 3, 3, 4)))
            )

    def draw(self, frame, center, size, frame_index, opacity=1.0):
        """Render the sampled image with breathing, drift, and twinkling dots."""
        """Render particles in the source image's silhouette with lively drift."""
        opacity = max(0.0, min(1.0, opacity))
        if opacity == 0:
            return
        width, height = size
        # Small breathing and rotation make the formed fire feel energetic
        # while the particles continue to read clearly as the fire shape.
        pulse = 1.0 + 0.045 * math.sin(frame_index * 0.09)
        for nx, ny, color, phase, speed, base_radius in self.particles:
            source_x, source_y = nx * width * pulse, ny * height * pulse
            drift = max(width, height) * 0.018
            x = source_x + math.sin(frame_index * 0.12 * speed + phase) * drift
            y = source_y + math.cos(frame_index * 0.105 * speed + phase) * drift
            twinkle = 0.68 + 0.32 * (0.5 + 0.5 * math.sin(frame_index * 0.18 + phase))
            particle_color = tuple(min(255, int(channel * twinkle * opacity)) for channel in color)
            radius = max(1, int(base_radius * (0.8 + twinkle * 0.45)))
            cv2.circle(
                frame,
                (center[0] + int(x), center[1] + int(y)),
                radius,
                particle_color,
                -1,
                cv2.LINE_AA,
            )


class ParticleAtom:
    """Draw a dense element-colored core with a small moving particle halo."""

    def __init__(self, color, seed, particle_count=72):
        """Create a repeatable particle layout for one element's reset atom."""
        self.color = color  # OpenCV BGR color for this element's particles.
        rng = random.Random(seed)
        self.particles = []
        for index in range(particle_count):
            # Most particles stay close to the nucleus; a smaller group forms
            # the gently scattered outer cloud.
            scattered = index >= int(particle_count * 0.72)
            angle = rng.uniform(0, math.tau)
            distance = rng.uniform(0.28, 0.48) if scattered else min(0.42, rng.expovariate(5.5))
            speed = rng.uniform(0.9, 2.0) * (1 if index % 2 else -1)
            # Chunkier dots stay legible over a live camera image, including
            # the smaller scattered particles.
            radius = rng.choice((3, 3, 4, 5)) if not scattered else rng.choice((2, 3, 4))
            self.particles.append((angle, distance, speed, radius, scattered))

    def draw(self, frame, center, size, frame_index, opacity=1.0):
        """Render the breathing nucleus, elliptical tracks, and orbiting dots."""
        opacity = max(0.0, min(1.0, opacity))
        if opacity <= 0:
            return

        radius = max(10, size // 2)
        beat = 0.5 + 0.5 * math.sin(frame_index * 0.11)
        breathing_radius = max(5, int(radius * (0.27 + beat * 0.08)))

        # Rotating elliptical tracks make the clusters read as atoms while
        # their phase changes keep the reset animation visibly in motion.
        track_color = tuple(min(255, int(channel * 0.48 * opacity)) for channel in self.color)
        cv2.ellipse(frame, center, (max(8, int(radius * 0.43)), max(5, int(radius * 0.19))),
                    frame_index * 1.8, 0, 360, track_color, 1, cv2.LINE_AA)
        cv2.ellipse(frame, center, (max(8, int(radius * 0.34)), max(5, int(radius * 0.25))),
                    -frame_index * 1.25 + 65, 0, 360, track_color, 1, cv2.LINE_AA)

        # The nucleus visibly breathes, with a brighter core over its glow.
        glow = tuple(min(255, int(channel * (0.30 + beat * 0.18) * opacity)) for channel in self.color)
        nucleus = tuple(min(255, int(channel * opacity)) for channel in self.color)
        cv2.circle(frame, center, breathing_radius, glow, -1, cv2.LINE_AA)
        cv2.circle(frame, center, max(4, int(breathing_radius * 0.52)), nucleus, -1, cv2.LINE_AA)

        for angle, distance, speed, dot_radius, scattered in self.particles:
            # Outer particles travel around a short orbit; the dense core
            # particles make smaller local motions and never drift far away.
            phase = angle + frame_index * 0.085 * speed
            radial_breath = 1.0 + 0.24 * math.sin(frame_index * 0.09 * abs(speed) + angle)
            particle_radius = int(radius * distance * radial_breath)
            # A small secondary orbit gives each dot its own lively path.
            x = center[0] + int(math.cos(phase) * particle_radius + math.sin(phase * 1.7) * radius * 0.055)
            y = center[1] + int(math.sin(phase) * particle_radius + math.cos(phase * 1.4) * radius * 0.055)
            twinkle = 0.70 + 0.30 * (0.5 + 0.5 * math.sin(frame_index * 0.16 + angle * 2))
            brightness = (0.78 if scattered else 1.0) * twinkle
            color = tuple(min(255, int(channel * brightness * opacity)) for channel in self.color)
            animated_dot_radius = max(2, int(dot_radius * (0.8 + twinkle * 0.5)))
            cv2.circle(frame, (x, y), animated_dot_radius, color, -1, cv2.LINE_AA)
