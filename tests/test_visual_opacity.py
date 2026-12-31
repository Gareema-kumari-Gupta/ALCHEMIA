"""Tests that element overlays respect opacity and clip to the frame."""

import numpy as np
import pytest

from alchemia.visuals.air import Air
from alchemia.visuals.fire import Fire
from alchemia.visuals.water import Water


@pytest.mark.parametrize("visual_type", [Air, Fire, Water])
def test_element_draw_respects_zero_and_full_opacity(visual_type):
    visual = visual_type.__new__(visual_type)
    visual.image = np.zeros((4, 4, 4), dtype=np.uint8)
    visual.image[:, :, :3] = (20, 80, 240)
    visual.image[:, :, 3] = 255

    hidden_frame = np.zeros((8, 8, 3), dtype=np.uint8)
    visual.draw(hidden_frame, 2, 2, 4, 4, opacity=0)
    assert np.count_nonzero(hidden_frame) == 0

    visible_frame = np.zeros((8, 8, 3), dtype=np.uint8)
    visual.draw(visible_frame, 2, 2, 4, 4, opacity=1)
    assert np.array_equal(visible_frame[2:6, 2:6], visual.image[:, :, :3])


def test_element_draw_clips_images_at_frame_edges():
    visual = Air.__new__(Air)
    visual.image = np.full((4, 4, 4), 255, dtype=np.uint8)
    frame = np.zeros((5, 5, 3), dtype=np.uint8)

    visual.draw(frame, -2, -2, 4, 4)

    assert np.all(frame[:2, :2] == 255)
    assert np.count_nonzero(frame[2:, :]) == 0
