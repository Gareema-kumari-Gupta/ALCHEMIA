def update_active_element(active_element, gesture):
    """
    Update the active element based on the detected gesture.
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
