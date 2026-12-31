"""Tests for smooth position, size, and orbit calculations."""

import math

from alchemia.visuals.transition import ElementTransition, orbit_pose


def test_transition_starts_at_start_pose_and_finishes_at_end_pose():
    transition = ElementTransition((10, 20), (30, 40), (110, 220), (90, 100), duration=4)

    first_center, first_size, first_progress = transition.next_pose()
    assert first_center == (26, 51)
    assert first_size == (39, 49)
    assert 0 < first_progress < 1

    for _ in range(3):
        final_center, final_size, final_progress = transition.next_pose()

    assert final_center == (110, 220)
    assert final_size == (90, 100)
    assert final_progress == 1
    assert transition.finished


def test_transition_duration_is_at_least_one_frame():
    transition = ElementTransition((0, 0), (1, 1), (5, 5), (10, 10), duration=0)

    assert transition.duration == 1
    assert transition.next_pose() == ((5, 5), (10, 10), 1.0)
    assert transition.finished


def test_orbit_pose_uses_requested_radius_and_angle():
    center, size = orbit_pose((100, 100), 20, math.pi / 2, (32, 48))

    assert center == (100, 120)
    assert size == (32, 48)
