"""Tests for gesture routing and hand landmark conversion in the app."""

from types import SimpleNamespace

from alchemia import app


def test_classify_gesture_maps_each_pose(monkeypatch):
    monkeypatch.setattr(app, "fist", lambda hand: False)
    monkeypatch.setattr(app, "point", lambda hand: True)
    monkeypatch.setattr(app, "peace", lambda hand: False)
    monkeypatch.setattr(app, "open_palm", lambda hand: False)
    assert app.classify_gesture([]) == "POINT"

    monkeypatch.setattr(app, "point", lambda hand: False)
    monkeypatch.setattr(app, "peace", lambda hand: True)
    assert app.classify_gesture([]) == "PEACE"

    monkeypatch.setattr(app, "peace", lambda hand: False)
    monkeypatch.setattr(app, "open_palm", lambda hand: True)
    assert app.classify_gesture([]) == "open_palm"


def test_classify_gesture_prioritizes_reset_and_unknown(monkeypatch):
    monkeypatch.setattr(app, "fist", lambda hand: True)
    monkeypatch.setattr(app, "point", lambda hand: True)
    assert app.classify_gesture([]) == "FIST"

    monkeypatch.setattr(app, "fist", lambda hand: False)
    monkeypatch.setattr(app, "point", lambda hand: False)
    monkeypatch.setattr(app, "peace", lambda hand: False)
    monkeypatch.setattr(app, "open_palm", lambda hand: False)
    assert app.classify_gesture([]) == "UNKNOWN"


def test_hand_center_and_size_convert_normalized_landmarks():
    frame = SimpleNamespace(shape=(200, 400, 3))
    hand = [SimpleNamespace(x=0.25, y=0.2), SimpleNamespace(x=0.75, y=0.8)]

    center, size = app.hand_center_and_size(hand, frame)

    assert center == (200, 100)
    # The helper returns the larger bounding-box dimension: width=200,
    # height=120, so the enclosing square side is 200 pixels.
    assert size == 200
