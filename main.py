# ============================================================
# 1. IMPORTING LIBRARIES AND PROJECT MODULES
# ============================================================

import cv2

# OpenCV: Used to access the camera, display the camera feed,
# draw circles, draw rectangles, and display text on the frame.

import math

# Python's math module: Provides mathematical functions.
# It was useful for calculating distances between landmarks
# in our gesture classifier.

import mediapipe as mp

# MediaPipe: Used for hand tracking and detecting hand landmarks.
# We use the alias 'mp' to access MediaPipe features more easily.

from mediapipe.tasks.python.vision import (
    HandLandmarker,
    HandLandmarkerOptions,
    RunningMode,
)

# These are MediaPipe components used to configure and run
# the hand landmark detection model.
#
# NOTE: Our HandTracker class already handles these imports
# internally, so they aren't needed directly in this file.

from mediapipe.tasks.python.core.base_options import BaseOptions

# BaseOptions helps configure the model, including specifying
# the location of the hand_landmarker.task model file.
#
# This is also handled inside our HandTracker class.

from alchemia.gestures.hand_tracker import HandTracker

# Imports our own HandTracker class.
# This class manages the webcam and asks MediaPipe to detect
# hand landmarks in each camera frame.


from alchemia.gestures.gesture_classifier import distance, fist, point, open_palm, peace

# Imports our gesture recognition functions.
#
# distance() calculates the distance between two landmarks.
# fist() checks whether the hand forms a fist.
# point() checks whether the index finger is pointing.
# open_palm() checks whether the hand forms a open_palm gesture.
# peace() checks whether the hand forms a peace gesture.

from alchemia.gestures.gesture_toggle import update_active_element

# Load the Fire image
fire_image = cv2.imread(
    "assets/images/fire.png",
    cv2.IMREAD_UNCHANGED
)

if fire_image is None:
    print("Error: Fire image could not be loaded!")
else:
    # Resize Fire image to fit the camera frame
    print("Fire image loaded and resized successfully!")


active_element = None

# ============================================================
# 2. INITIALIZING THE HAND TRACKER
# ============================================================

tracker = HandTracker()

# Creates an object of the HandTracker class.

# When this object is created, its __init__() method runs.
# It initializes the MediaPipe hand detector and opens the webcam.

# We can now use tracker.get_frame() to receive camera frames
# and the detected hand landmarks.

animation_frame = 0

# ============================================================
# 3. MAIN CAMERA LOOP
# ============================================================

while True:
    # This loop keeps running continuously until the user
    # presses the 'q' key.

    # Every iteration processes a new camera frame.

    animation_frame += 1

    frame, hands = tracker.get_frame()

    # get_frame() returns TWO things:

    # 1. frame:
    #    The current image captured by the webcam.

    # 2. hands:
    #    The hand landmarks detected by MediaPipe.

    # If no hand is detected, hands will be empty or None,
    # depending on how our HandTracker returns its result.

    # Resize Fire image to match the current camera frame
    # Display Fire only when FIRE is the active element.a

    # ========================================================
    # 3.1 CHECK WHETHER A HAND IS DETECTED
    # ========================================================

    if hands:
        # Python checks whether 'hands' contains detected hands.

        # If a hand is detected, the code inside this block runs.
        # Otherwise, Python skips this block.

        for hand in hands:
            # Loops through every detected hand.

            # Each 'hand' contains 21 landmarks.
            # Each landmark has normalized x, y and z coordinates.

            # =================================================
            # 3.2 GESTURE CLASSIFICATION
            # =================================================

            if fist(hand):
                detected_gesture = "FIST"
                gesture = "RESET"
                color = (125, 125, 125)

            elif point(hand):
                detected_gesture = "POINT"
                gesture = "AIR"
                color = (0, 255, 0)

            elif peace(hand):
                detected_gesture = "PEACE"
                gesture = "WATER"
                color = (255, 0, 0)

            elif open_palm(hand):
                detected_gesture = "open_palm"
                gesture = "FIRE"
                color = (0, 0, 255)

            else:
                detected_gesture = "UNKNOWN"
                gesture = "UNKNOWN"
                color = (0, 0, 0)

                # Update the active element AFTER detecting the gesture.
            active_element = update_active_element(active_element, detected_gesture)

            # Each function checks whether the detected hand
            # matches a particular gesture.

            # The first matching condition determines the gesture.

            # gesture stores the name of the detected gesture.
            # color stores the colour used to display that gesture.

            # OpenCV uses BGR colour format:
            # B = Blue, G = Green, R = Red.

            # =================================================
            # 3.3 DISPLAY THE GESTURE NAME
            # =================================================

            cv2.putText(
                frame, gesture, (10, 30), cv2.FONT_HERSHEY_SIMPLEX, 1.0, color, 2
            )

            # putText() draws text on the camera frame.

            # frame:
            # The image on which the text will be displayed.

            # gesture:
            # The text we want to display.

            # (10, 30):
            # The position of the text.
            # x = 10 pixels from the left.
            # y = 30 pixels from the top.

            # FONT_HERSHEY_SIMPLEX:
            # The font style.

            # 1.0:
            # Font size.

            # color:
            # Text colour.

            # 2:
            # Thickness of the text.

            # =================================================
            # 3.4 COLLECT ALL 21 LANDMARK COORDINATES
            # =================================================

            points = []

            # Creates an empty list.
            #
            # We will store the pixel coordinates of all
            # 21 detected landmarks inside this list.
            #
            # Each entry will look like:
            # (x_coordinate, y_coordinate)

            for landmark in hand:
                # Goes through each of the 21 landmarks.

                x = int(landmark.x * frame.shape[1])

                # landmark.x is a NORMALIZED x-coordinate.
                #
                # Its value is generally between 0 and 1.
                #
                # frame.shape[1] gives us the frame width
                # in pixels.
                #
                # Multiplying them converts the normalized
                # coordinate into an actual pixel coordinate.
                #
                # int() converts the result into an integer
                # because OpenCV drawing functions use pixel
                # positions represented by integers.

                y = int(landmark.y * frame.shape[0])

                # landmark.y is a NORMALIZED y-coordinate.
                #
                # frame.shape[0] gives us the frame height
                # in pixels.
                #
                # Multiplying them converts the normalized
                # coordinate into a pixel coordinate.
                #
                # Remember:
                # In an image, the y-coordinate increases
                # as we move DOWN the screen.

                points.append((x, y))

                # Stores the x and y coordinates together
                # as a tuple inside our points list.
                #
                # Example:
                # points = [(100, 150), (120, 180), ...]
                #
                # After the loop finishes, the list contains
                # the pixel coordinates of all 21 landmarks.

            # =================================================
            # 3.5 SEPARATE X AND Y COORDINATES
            # =================================================

            x_coords = [point[0] for point in points]

            # Extracts ONLY the x-coordinate from every
            # (x, y) pair inside the points list.
            #
            # point[0] means the FIRST value of the tuple.
            #
            # Example:
            # points = [(100, 150), (120, 180), (140, 200)]
            #
            # x_coords = [100, 120, 140]

            y_coords = [point[1] for point in points]

            # Extracts ONLY the y-coordinate from every
            # (x, y) pair.
            #
            # point[1] means the SECOND value of the tuple.
            #
            # Example:
            # y_coords = [150, 180, 200]

            # =================================================
            # 3.6 FIND THE FOUR EXTREME BOUNDARIES
            # =================================================

            min_x = min(x_coords)

            # Finds the smallest x-coordinate.
            # This represents the LEFTMOST landmark.

            max_x = max(x_coords)

            # Finds the largest x-coordinate.
            # This represents the RIGHTMOST landmark.

            min_y = min(y_coords)

            # Finds the smallest y-coordinate.
            # This represents the TOPMOST landmark.

            max_y = max(y_coords)

            # Finds the largest y-coordinate.
            # This represents the BOTTOMMOST landmark.

            # Together, these four values describe the
            # rectangular boundary around the detected hand.

            box_width = max_x - min_x
            box_height = max_y - min_y

            center_x = (min_x + max_x) // 2
            center_y = (min_y + max_y) // 2

            fire_width = int(box_width * 1.5)
            fire_height = int(box_height * 1.5)

            flicker = math.sin(animation_frame * 0.1)

            fire_width = int(fire_width * (1 + flicker * 0.112))
            fire_height = int(fire_height * (1 + flicker * 0.112))

            fire_x = center_x - fire_width // 2
            fire_y = center_y - fire_height // 2

            if active_element == "FIRE":

                fire_resized = cv2.resize(fire_image, (fire_width, fire_height))

                # Keep Fire inside the camera frame
                x1 = max(0, fire_x)
                y1 = max(0, fire_y)

                x2 = min(frame.shape[1], fire_x + fire_width)
                y2 = min(frame.shape[0], fire_y + fire_height)

                # Calculate which part of the Fire image is visible
                fire_x1 = x1 - fire_x
                fire_y1 = y1 - fire_y

                fire_x2 = fire_x1 + (x2 - x1)
                fire_y2 = fire_y1 + (y2 - y1)

                # Place the visible portion of Fire inside the camera frame
                if x1 < x2 and y1 < y2:

                    # Select the visible portion of the Fire image
                    fire_crop = fire_resized[fire_y1:fire_y2, fire_x1:fire_x2]

                    # Separate colour and transparency
                    fire_rgb = fire_crop[:, :, :3]
                    fire_alpha = fire_crop[:, :, 3]

                    # Convert transparency values from 0–255 to 0–1
                    alpha = fire_alpha.astype(float) / 255.0

                    # Make Fire a little more translucent
                    alpha = alpha * 1.0

                    # Add a channel dimension so alpha can blend all 3 colour channels
                    alpha = alpha[:, :, None]

                    # Get the corresponding camera region
                    background = frame[y1:y2, x1:x2]

                    # Blend the Fire image with the camera
                    blended = (
                        background * (1 - alpha) +
                        fire_rgb * alpha
                    )

                    # Put the blended result back into the camera frame
                    frame[y1:y2, x1:x2] = blended.astype("uint8")

            # =================================================
            # 3.7 CALCULATE THE WIDTH AND HEIGHT
            # =================================================

            width = max_x - min_x

            # Calculates the horizontal distance between
            # the leftmost and rightmost landmarks.

            height = max_y - min_y

            # Calculates the vertical distance between
            # the topmost and bottommost landmarks.

            # =================================================
            # 3.8 CALCULATE THE SQUARE SIDE LENGTH
            # =================================================

            side = max(width, height)

            # We want a SQUARE, not a rectangle.
            #
            # A square must have equal width and height.
            #
            # max() chooses whichever dimension is larger.
            #
            # Example:
            # width = 180 pixels
            # height = 240 pixels
            #
            # side = 240 pixels
            #
            # This ensures that the square is large enough
            # to contain the entire rectangular hand boundary.

            # =================================================
            # 3.9 FIND THE CENTRE OF THE HAND
            # =================================================

            center_x = (min_x + max_x) // 2

            # Calculates the horizontal centre of the
            # rectangular boundary.
            #
            # // performs floor division and gives an integer.

            center_y = (min_y + max_y) // 2

            # Calculates the vertical centre of the
            # rectangular boundary.

            # =================================================
            # 3.10 CALCULATE THE TOP-LEFT CORNER OF THE SQUARE
            # =================================================

            half_side = side // 2

            # Finds half the length of the square.
            #
            # We need this because we are positioning
            # the square using its centre.

            square_x = center_x - half_side

            # Calculates the x-coordinate of the square's
            # TOP-LEFT corner.
            #
            # We move half the square's width to the left
            # from its centre.

            square_y = center_y - half_side

            # Calculates the y-coordinate of the square's
            # TOP-LEFT corner.
            #
            # We move half the square's height upwards
            # from its centre.

            # =================================================
            # 3.11 DRAW THE SQUARE AROUND THE HAND
            # =================================================

            padding = 15

            cv2.rectangle(
                frame,
                (square_x - padding, square_y - padding),
                (square_x + side + padding, square_y + side + padding),
                (0, 255, 255),
                2,
            )

            # rectangle() draws a rectangle on our camera frame.
            #
            # Since we use the SAME value for width and height,
            # the rectangle becomes a square.
            #
            # frame:
            # The camera image on which we draw.
            #
            # (square_x, square_y):
            # The TOP-LEFT corner of the square.
            #
            # (square_x + side, square_y + side):
            # The BOTTOM-RIGHT corner of the square.
            #
            # (0, 255, 255):
            # The square's colour in BGR format.
            # This gives us YELLOW.
            #
            # 2:
            # Thickness of the square's border in pixels.

            # =================================================
            # 3.12 DRAW THE 21 LANDMARK DOTS
            # =================================================

            for x, y in points:

                cv2.circle(frame, (x, y), 5, color, -1)

                # circle() draws a circle at each landmark.
                #
                # frame:
                # The camera image on which we draw.
                #
                # (x, y):
                # The pixel position of the landmark.
                #
                # 5:
                # Radius of the circle in pixels.
                #
                # color:
                # The colour depends on the detected gesture.
                #
                # -1:
                # Fills the circle completely.
                #
                # This loop runs once for every stored landmark.
                # Therefore, we draw 21 dots for each detected hand.

    # ========================================================
    # 3.13 DISPLAY THE CAMERA FRAME
    # ========================================================

    cv2.imshow("Hand Tracking", frame)

    # Displays the processed camera frame in a window
    # named "Hand Tracking".
    #
    # The frame now contains:
    # - The camera feed.
    # - The detected gesture name.
    # - The square around the hand.
    # - The 21 landmark dots.

    # ========================================================
    # 3.14 CHECK WHETHER THE USER WANTS TO EXIT
    # ========================================================

    if cv2.waitKey(1) & 0xFF == ord("q"):
        break

    # waitKey(1) waits briefly for a keyboard input.
    #
    # & 0xFF extracts the relevant 8-bit keyboard value.
    #
    # ord("q") gives us the numerical keyboard code for 'q'.
    #
    # If the user presses 'q', break stops the while loop.
    # Otherwise, the camera loop continues.


# ============================================================
# 4. CLEANUP
# ============================================================

tracker.close()

# Calls the close() method of our HandTracker object.
#
# This releases the webcam and closes the MediaPipe detector.
# Releasing the camera is important so other applications
# can use it afterwards.


cv2.destroyAllWindows()

# Closes all OpenCV windows created by this program.
# This prevents the camera window from remaining open
# after the program has finished.
