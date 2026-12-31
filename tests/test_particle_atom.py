"""Tests for the reset gesture's compact animated particle atoms."""

import numpy as np

from alchemia.visuals.particle_atom import ParticleAtom


def test_particle_atom_draws_a_center_and_a_bounded_cloud():
    atom = ParticleAtom((30, 115, 255), seed=4, particle_count=40)
    frame = np.zeros((200, 200, 3), dtype=np.uint8)

    atom.draw(frame, (100, 100), size=60, frame_index=12)

    # The nucleus/glow and particles all paint pixels near the supplied center;
    # the configured particle radii keep the cloud local to its atom.
    assert np.any(frame[96:105, 96:105] != 0)
    painted_y, painted_x = np.where(np.any(frame != 0, axis=2))
    assert np.max(np.hypot(painted_x - 100, painted_y - 100)) <= 35


def test_particle_atom_opacity_zero_draws_nothing():
    atom = ParticleAtom((30, 115, 255), seed=4)
    frame = np.zeros((100, 100, 3), dtype=np.uint8)

    atom.draw(frame, (50, 50), size=40, frame_index=0, opacity=0)

    assert not np.any(frame)
