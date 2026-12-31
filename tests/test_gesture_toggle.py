"""Unit checks for element selection persistence and fist reset behavior."""

from alchemia.gestures.gesture_toggle import update_active_element


def test_peace_activates_water():
    """Peace sign should activate WATER."""

    active_element = None

    result = update_active_element(active_element, "PEACE")

    assert result == "WATER"


def test_active_water_does_not_change_to_fire():
    """WATER should remain active even when open_palm is detected."""

    active_element = "WATER"

    result = update_active_element(active_element, "open_palm")

    assert result == "WATER"


def test_active_water_does_not_change_to_air():
    """WATER should remain active even when point is detected."""

    active_element = "WATER"

    result = update_active_element(active_element, "POINT")

    assert result == "WATER"


def test_fist_resets_active_element():
    """Fist should reset the active element."""

    active_element = "WATER"

    result = update_active_element(active_element, "FIST")

    assert result is None


def test_open_palm_activates_fire_after_reset():
    """open_palm should activate FIRE when nothing is active."""

    active_element = None

    result = update_active_element(active_element, "open_palm")

    assert result == "FIRE"


def test_fire_stays_active_until_fist():
    """Other gestures should not change FIRE."""

    active_element = "FIRE"

    result = update_active_element(active_element, "PEACE")

    assert result == "FIRE"
