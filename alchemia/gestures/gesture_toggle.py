"""Map recognized gesture names to the currently active element."""


def update_active_element(active_element, gesture):
    """Reset on a fist or select an element when none is currently active.

    Gestures are ``PEACE`` for water, ``open_palm`` for fire, and ``POINT``
    for air. Once selected, an element remains active until a fist resets it.
    """

    # Fist always resets the active element.
    if gesture == "FIST":
        return None

    # Only activate an element when nothing is currently active.
    if active_element is None:

        if gesture == "PEACE":
            return "WATER"

        elif gesture == "open_palm":
            return "FIRE"

        elif gesture == "POINT":
            return "AIR"

    # If an element is already active, keep it unchanged.
    return active_element
