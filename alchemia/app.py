"""Coordinate camera input, gesture selection, and element rendering.

The entry point stays in ``main.py``; this module owns the application loop
so camera, gesture, and drawing code do not get mixed into that entry point.
"""

import math

import cv2

from alchemia.gestures.gesture_classifier import fist, open_palm, peace, point
from alchemia.gestures.gesture_toggle import update_active_element
from alchemia.gestures.hand_tracker import HandTracker
from alchemia.visuals.air import Air
from alchemia.visuals.fire import Fire
from alchemia.visuals.particle_atom import ParticleAtom, ParticleImage
from alchemia.visuals.transition import ElementTransition, orbit_pose
from alchemia.visuals.water import Water


# Keep all configurable display sizing in one place. The selected element is
# four times this base size; reset/orbit sprites use the base size.
ELEMENT_SIZE_FRACTION = 0.20
SELECTED_ELEMENT_SCALE = 4
ORBIT_SPEED = 0.045


def classify_gesture(hand):
    """Return the internal gesture key for a detected 21-point hand."""
    # Check fist first because it is the reset gesture; then map each pose to
    # the element it selects. The fallback preserves the current selection.
    if fist(hand):
        return "FIST"
    if point(hand):
        return "POINT"
    if peace(hand):
        return "PEACE"
    if open_palm(hand):
        return "open_palm"
    return "UNKNOWN"


def hand_center_and_size(hand, frame):
    """Convert normalized landmarks into a pixel center and bounding size."""
    # MediaPipe landmark coordinates range from 0 to 1, so multiply by the
    # frame dimensions to get OpenCV pixel coordinates.
    xs = [int(landmark.x * frame.shape[1]) for landmark in hand]
    ys = [int(landmark.y * frame.shape[0]) for landmark in hand]
    center = ((min(xs) + max(xs)) // 2, (min(ys) + max(ys)) // 2)
    size = max(max(xs) - min(xs), max(ys) - min(ys))
    return center, size


def draw_orbit(frame, particle_atoms, center, hand_size, frame_index, sprite_size, opacity=1.0):
    """Draw three colored particle atoms orbiting the hand center."""
    orbit_radius = max(12, hand_size // 2 + 11)
    atom_size = max(36, int(min(sprite_size) * 1.35))
    for index, atom in enumerate(particle_atoms):
        angle = frame_index * ORBIT_SPEED + index * (2 * math.pi / len(particle_atoms))
        x = center[0] + int(math.cos(angle) * orbit_radius)
        y = center[1] + int(math.sin(angle) * orbit_radius)
        atom.draw(frame, (x, y), atom_size, frame_index, opacity)


def draw_selected_element(frame, element, center, sprite_size, frame_index):
    """Draw the selected image enlarged with a smooth breathing pulse."""
    # A sine wave makes the image repeatedly grow and shrink without jumps.
    pulse = 1.0 + 0.12 * math.sin(frame_index * 0.1)
    width = int(sprite_size[0] * SELECTED_ELEMENT_SCALE * pulse)
    height = int(sprite_size[1] * SELECTED_ELEMENT_SCALE * pulse)
    element.draw(frame, center[0] - width // 2, center[1] - height // 2, width, height)


def draw_transition_pose(frame, element, center, size, opacity=1.0):
    """Draw an element at a center/size returned by ElementTransition."""
    element.draw(
        frame, center[0] - size[0] // 2, center[1] - size[1] // 2,
        size[0], size[1], opacity,
    )


def draw_element_particles(frame, particle_image, center, size, frame_index, opacity=1.0):
    """Draw an element entirely from particles, without its PNG overlay."""
    particle_image.draw(frame, center, size, frame_index, opacity)


def run():
    """Start the webcam loop and release camera/window resources on exit."""
    # Construct the visuals once so their source images are loaded only once.
    elements = {
        "FIRE": Fire("assets/images/fire.png"),
        "WATER": Water("assets/images/water.png"),
        "AIR": Air("assets/images/air.png"),
    }
    element_list = (elements["FIRE"], elements["WATER"], elements["AIR"])
    particle_images = {
        "FIRE": ParticleImage(elements["FIRE"].image, seed=41),
        "WATER": ParticleImage(
            elements["WATER"].image,
            seed=53,
            palette=(
                (255, 255, 255),  # bright white
                (255, 225, 190),  # pale icy blue
                (255, 110, 35),   # saturated blue
            ),
        ),
        "AIR": ParticleImage(elements["AIR"].image, seed=67),
    }
    particle_atoms = (
        ParticleAtom((30, 115, 255), seed=11),  # Fire: warm orange.
        ParticleAtom((255, 150, 35), seed=23),  # Water: bright blue.
        ParticleAtom((235, 245, 255), seed=37),  # Air: pale cyan-white.
    )
    tracker = HandTracker()
    active_element = None
    show_orbit = False
    orbit_frame = 0
    transition = None
    transition_element = None
    transition_direction = None

    try:
        while True:
            frame, hands = tracker.get_frame()
            # Camera failure returns no frame; stop cleanly instead of trying
            # to access dimensions on a missing image.
            if frame is None:
                break

            pulse_frame = orbit_frame
            if hands:
                for hand in hands:
                    gesture = classify_gesture(hand)
                    was_orbiting = show_orbit
                    previous_element = active_element
                    active_element = update_active_element(active_element, gesture)

                    # Reset shows all base-size orbit sprites. Element poses
                    # hide the orbit and select one enlarged image.
                    if gesture == "FIST":
                        show_orbit = True
                    elif gesture in ("POINT", "PEACE", "open_palm"):
                        show_orbit = False

                    center, hand_size = hand_center_and_size(hand, frame)
                    sprite_size = (
                        max(36, int(frame.shape[1] * ELEMENT_SIZE_FRACTION)),
                        max(36, int(frame.shape[0] * ELEMENT_SIZE_FRACTION)),
                    )
                    # The selected artwork scales with the detected hand.
                    # Multiplying by the existing 4x selected scale yields a
                    # final image about 1.2 times the hand-box side length.
                    selected_base_size = max(36, int(hand_size * 0.30))
                    selected_size = (
                        selected_base_size * SELECTED_ELEMENT_SCALE,
                        selected_base_size * SELECTED_ELEMENT_SCALE,
                    )

                    if gesture == "FIST":
                        if previous_element in elements and not was_orbiting:
                            # Animate the selected sprite back into its orbit
                            # slot while the two unselected sprites fade in.
                            element_index = {"FIRE": 0, "WATER": 1, "AIR": 2}[previous_element]
                            angle = orbit_frame * ORBIT_SPEED + element_index * (2 * math.pi / 3)
                            orbit_radius = max(12, hand_size // 2 + 11)
                            target_center, _ = orbit_pose(
                                center, orbit_radius, angle, sprite_size
                            )
                            transition = ElementTransition(
                                center, selected_size, target_center, sprite_size
                            )
                            transition_element = previous_element
                            transition_direction = "to_orbit"
                    elif was_orbiting and gesture in ("POINT", "PEACE", "open_palm"):
                        # Start the selected element at its current point on
                        # the orbit, then move/scale it toward the selected pose.
                        element_index = {"FIRE": 0, "WATER": 1, "AIR": 2}[active_element]
                        angle = orbit_frame * ORBIT_SPEED + element_index * (2 * math.pi / 3)
                        orbit_radius = max(12, hand_size // 2 + 11)
                        start_center, start_size = orbit_pose(
                            center, orbit_radius, angle, sprite_size
                        )
                        transition = ElementTransition(
                            start_center, start_size, center, selected_size
                        )
                        transition_element = active_element
                        transition_direction = "to_selected"

                    if show_orbit:
                        if transition is not None and transition_direction == "to_orbit" and not transition.finished:
                            pose_center, pose_size, progress = transition.next_pose()
                            for index, (key, element) in enumerate(elements.items()):
                                atom = particle_atoms[index]
                                angle = orbit_frame * ORBIT_SPEED + index * (2 * math.pi / 3)
                                radius = max(12, hand_size // 2 + 11)
                                atom_center = (
                                    center[0] + int(math.cos(angle) * radius),
                                    center[1] + int(math.sin(angle) * radius),
                                )
                                if key == transition_element:
                                    if key in particle_images:
                                        draw_element_particles(
                                            frame, particle_images[key], pose_center,
                                            pose_size, orbit_frame, 1.0 - progress,
                                        )
                                    else:
                                        draw_transition_pose(
                                            frame, element, pose_center, pose_size, 1.0 - progress
                                        )
                                    atom.draw(
                                        frame, atom_center,
                                        max(36, int(min(sprite_size) * 1.35)),
                                        orbit_frame, progress,
                                    )
                                else:
                                    atom.draw(frame, atom_center, max(24, min(sprite_size)), orbit_frame, progress)
                        else:
                            transition = None
                            draw_orbit(frame, particle_atoms, center, hand_size, orbit_frame, sprite_size)
                        orbit_frame += 1
                    elif active_element in elements:
                        if transition is not None and not transition.finished:
                            pose_center, pose_size, progress = transition.next_pose()
                            if active_element in particle_images:
                                draw_element_particles(
                                    frame, particle_images[active_element], pose_center,
                                    pose_size, orbit_frame,
                                )
                            else:
                                draw_transition_pose(
                                    frame, elements[active_element], pose_center, pose_size
                                )
                            # Remaining orbit images fade away as the chosen
                            # element expands into its active position.
                            for index, element in enumerate(element_list):
                                if element is elements[active_element]:
                                    continue
                                angle = orbit_frame * ORBIT_SPEED + index * (2 * math.pi / 3)
                                radius = max(12, hand_size // 2 + 11)
                                atom_center = (
                                    center[0] + int(math.cos(angle) * radius),
                                    center[1] + int(math.sin(angle) * radius),
                                )
                                particle_atoms[index].draw(
                                    frame, atom_center, max(36, int(min(sprite_size) * 1.35)),
                                    orbit_frame, 1.0 - progress,
                                )
                        else:
                            transition = None
                            if active_element in particle_images:
                                pulse = 1 + 0.12 * math.sin(pulse_frame * 0.1)
                                size = (int(selected_size[0] * pulse), int(selected_size[1] * pulse))
                                draw_element_particles(
                                    frame, particle_images[active_element], center, size, pulse_frame
                                )
                            else:
                                draw_selected_element(
                                    frame,
                                    elements[active_element],
                                    center,
                                    (selected_base_size, selected_base_size),
                                    pulse_frame,
                                )
                        orbit_frame += 1

            # Show the processed camera feed and exit when Q is pressed.
            cv2.imshow("Hand Tracking", frame)
            if cv2.waitKey(1) & 0xFF == ord("q"):
                break
    finally:
        # Always release the webcam/model, including if rendering raises.
        tracker.close()
        cv2.destroyAllWindows()
