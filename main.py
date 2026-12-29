# ============================================================
# ALCHEMIA - MAIN PROGRAM
# ============================================================
# This file connects the different parts of ALCHEMIA:
#
# 1. Hand tracking using MediaPipe.
# 2. Gesture recognition using our gesture classifier.
# 3. Fire image overlay using OpenCV.
# 4. Visual representation of hand landmarks and boundaries.
#
# The current goal is to detect a hand, identify its gesture,
# and display a Fire image over the live camera feed.
# ============================================================


# ============================================================
# 1. IMPORTING LIBRARIES AND PROJECT MODULES
# ============================================================

import cv2

# OpenCV:
# Used to access and process camera frames.
# It also allows us to resize images, blend images,
# draw circles and rectangles, and display text.


import math

# Python's math module:
# Provides mathematical functions.
# It was previously useful for calculating distances
# between hand landmarks in our gesture classifier.


import mediapipe as mp

# MediaPipe:
# Used for hand tracking and detecting hand landmarks.
# We use the alias 'mp' to access MediaPipe features.


from mediapipe.tasks.python.vision import (
    HandLandmarker,
    HandLandmarkerOptions,
    RunningMode,
)

# These MediaPipe components are used to configure
# and run the hand landmark detection model.
#
# NOTE:
# Our HandTracker class already handles this configuration,
# so these imports are not directly needed in this file.


from mediapipe.tasks.python.core.base_options import BaseOptions

# BaseOptions helps configure the MediaPipe model,
# including specifying the location of the model file.
#
# This is also handled internally by our HandTracker class.


from alchemia.gestures.hand_tracker import HandTracker

# Imports our own HandTracker class.
#
# This class manages the webcam and uses MediaPipe
# to detect hand landmarks in every camera frame.


from alchemia.gestures.gesture_classifier import (
    distance,
    fist,
    point,
    claw,
    peace
)

# Imports our gesture recognition functions.
#
# distance() calculates the distance between two landmarks.
# fist() checks whether the hand forms a fist.
# point() checks whether the index finger is pointing.
# claw() checks whether the hand forms a claw gesture.
# peace() checks whether the hand forms a peace gesture.


# ============================================================
# 2. LOADING THE FIRE IMAGE
# ============================================================

# Read the Fire image from the assets/images directory.
#
# cv2.imread() loads an image into memory.
# OpenCV represents images using NumPy arrays.
#
# The image is stored in the variable fire_image.

fire_image = cv2.imread("assets/images/fire.jpg")


# Check whether the image was loaded successfully.
#
# If OpenCV cannot find or read the image,
# imread() returns None.

if fire_image is None:

    print("Error: Fire image could not be loaded!")

else:

    # Resize the Fire image to 800 x 600 pixels.
    #
    # cv2.resize() expects dimensions in this order:
    # (width, height).
    #
    # This is an initial resize.
    # We will also resize it dynamically inside the
    # camera loop to match the actual camera frame.

    fire_image = cv2.resize(fire_image, (800, 600))

    print("Fire image loaded and resized successfully!")


# ============================================================
# 3. INITIALIZING THE HAND TRACKER
# ============================================================

# Create an object of our HandTracker class.

tracker = HandTracker()

# When this object is created, its __init__() method runs.
#
# It initializes the MediaPipe hand detector
# and opens the webcam.
#
# We can now use tracker.get_frame() to receive:
# 1. The current camera frame.
# 2. The detected hand landmarks.


# ============================================================
# 4. MAIN CAMERA LOOP
# ============================================================

# This loop continuously processes camera frames.
#
# It keeps running until the user presses the 'q' key.

while True:

    # --------------------------------------------------------
    # 4.1 CAPTURE A CAMERA FRAME AND DETECT HANDS
    # --------------------------------------------------------

    frame, hands = tracker.get_frame()

    # get_frame() returns TWO values:
    #
    # frame:
    # The current image captured by the webcam.
    #
    # hands:
    # The hand landmarks detected by MediaPipe.
    #
    # Each new iteration gives us a new camera frame.


    # --------------------------------------------------------
    # 4.2 RESIZE THE FIRE IMAGE TO MATCH THE CAMERA FRAME
    # --------------------------------------------------------

    # Camera resolutions can vary depending on the webcam.
    #
    # Instead of assuming that every camera produces
    # an 800 x 600 frame, we use the actual dimensions
    # of the current frame.

    fire_resized = cv2.resize(
        fire_image,
        (frame.shape[1], frame.shape[0])
    )

    # frame.shape[1] gives the frame width.
    # frame.shape[0] gives the frame height.
    #
    # cv2.resize() expects (width, height).


    # --------------------------------------------------------
    # 4.3 BLEND THE FIRE IMAGE WITH THE CAMERA FRAME
    # --------------------------------------------------------

    frame = cv2.addWeighted(
        frame, 1,
        fire_resized, 0.5,
        0
    )

    # addWeighted() combines two images using weighted values.
    #
    # General structure:
    # cv2.addWeighted(src1, alpha, src2, beta, gamma)
    #
    # src1:
    # The first image (our camera frame).
    #
    # alpha = 1:
    # Weight given to the camera frame.
    #
    # src2:
    # The second image (our Fire image).
    #
    # beta = 0.5:
    # Weight given to the Fire image.
    #
    # gamma = 0:
    # An additional brightness value.
    #
    # Both images must have the same dimensions.
    #
    # IMPORTANT:
    # This currently overlays the Fire image over the
    # ENTIRE camera frame.
    #
    # Later, we will position it inside the square
    # surrounding the detected hand.


    # ========================================================
    # 5. HAND DETECTION AND GESTURE PROCESSING
    # ========================================================

    # Check whether MediaPipe detected a hand.
    #
    # If hands contains detected landmarks,
    # the code inside this condition will execute.

    if hands:

        # Loop through every detected hand.
        #
        # Each hand contains 21 landmarks.

        for hand in hands:

            # ------------------------------------------------
            # 5.1 GESTURE CLASSIFICATION
            # ------------------------------------------------

            # Check which gesture the detected hand represents.
            #
            # Each function returns True if its gesture
            # conditions are satisfied.

            if fist(hand):

                gesture = "RESET"
                color = (125, 125, 125)

            elif point(hand):

                gesture = "AIR"
                color = (0, 255, 0)

            elif peace(hand):

                gesture = "WATER"
                color = (255, 0, 0)

            elif claw(hand):

                gesture = "FIRE"
                color = (0, 0, 255)

            else:

                gesture = "UNKNOWN"
                color = (0, 0, 0)

            # The first matching condition determines
            # the gesture assigned to the hand.
            #
            # gesture stores the detected gesture name.
            # color stores the colour used to represent it.
            #
            # OpenCV uses BGR colour format:
            # B = Blue
            # G = Green
            # R = Red


            # ------------------------------------------------
            # 5.2 DISPLAY THE GESTURE NAME
            # ------------------------------------------------

            cv2.putText(
                frame,
                gesture,
                (10, 30),
                cv2.FONT_HERSHEY_SIMPLEX,
                1.0,
                color,
                2
            )

            # putText() draws text on an image.
            #
            # frame:
            # The image on which we want to display text.
            #
            # gesture:
            # The text we want to display.
            #
            # (10, 30):
            # Position of the text.
            # x = 10 pixels from the left.
            # y = 30 pixels from the top.
            #
            # FONT_HERSHEY_SIMPLEX:
            # Font style.
            #
            # 1.0:
            # Font scale (size).
            #
            # color:
            # Colour of the text.
            #
            # 2:
            # Thickness of the text.


            # ------------------------------------------------
            # 5.3 COLLECT ALL 21 LANDMARK COORDINATES
            # ------------------------------------------------

            # Create an empty list to store landmark positions.
            #
            # Each landmark will be represented as:
            # (x_coordinate, y_coordinate)

            points = []

            # Loop through all 21 landmarks of the detected hand.

            for landmark in hand:

                # MediaPipe provides NORMALIZED coordinates.
                #
                # Normalized coordinates generally range
                # from 0.0 to 1.0.
                #
                # To convert them into pixel coordinates,
                # multiply them by the camera frame dimensions.

                x = int(landmark.x * frame.shape[1])

                # landmark.x:
                # Normalized horizontal position.
                #
                # frame.shape[1]:
                # Width of the camera frame in pixels.
                #
                # int():
                # Converts the result into an integer because
                # OpenCV drawing functions use integer positions.


                y = int(landmark.y * frame.shape[0])

                # landmark.y:
                # Normalized vertical position.
                #
                # frame.shape[0]:
                # Height of the camera frame in pixels.
                #
                # Remember:
                # In an image, the y-coordinate increases
                # as we move DOWN the screen.


                # Store both coordinates together as a tuple.
                #
                # Example:
                # (100, 150)

                points.append((x, y))

            # After this loop, points contains the pixel
            # coordinates of all 21 landmarks.


            # ------------------------------------------------
            # 5.4 SEPARATE X AND Y COORDINATES
            # ------------------------------------------------

            # Extract the x-coordinate from every tuple.
            #
            # point[0] means the first value of a tuple.

            x_coords = [point[0] for point in points]

            # Example:
            # points = [(100, 150), (120, 180), (140, 200)]
            #
            # x_coords = [100, 120, 140]


            # Extract the y-coordinate from every tuple.
            #
            # point[1] means the second value of a tuple.

            y_coords = [point[1] for point in points]

            # Example:
            # y_coords = [150, 180, 200]


            # ------------------------------------------------
            # 5.5 FIND THE FOUR EXTREME BOUNDARIES
            # ------------------------------------------------

            # Find the smallest x-coordinate.
            # This represents the LEFTMOST landmark.

            min_x = min(x_coords)


            # Find the largest x-coordinate.
            # This represents the RIGHTMOST landmark.

            max_x = max(x_coords)


            # Find the smallest y-coordinate.
            # This represents the TOPMOST landmark.

            min_y = min(y_coords)


            # Find the largest y-coordinate.
            # This represents the BOTTOMMOST landmark.

            max_y = max(y_coords)

            # Together, these four values describe
            # the rectangular boundary around the hand.


            # ------------------------------------------------
            # 5.6 CALCULATE THE WIDTH AND HEIGHT
            # ------------------------------------------------

            # Horizontal distance between the leftmost
            # and rightmost landmarks.

            width = max_x - min_x


            # Vertical distance between the topmost
            # and bottommost landmarks.

            height = max_y - min_y


            # ------------------------------------------------
            # 5.7 CALCULATE THE SQUARE SIDE LENGTH
            # ------------------------------------------------

            # We want a SQUARE rather than a rectangle.
            #
            # A square has equal width and height.
            #
            # max() chooses whichever dimension is larger.

            side = max(width, height)

            # Example:
            # width = 180 pixels
            # height = 240 pixels
            #
            # side = 240 pixels
            #
            # This makes the square large enough to contain
            # the entire rectangular hand boundary.


            # ------------------------------------------------
            # 5.8 FIND THE CENTRE OF THE HAND
            # ------------------------------------------------

            # Calculate the horizontal centre of the hand boundary.

            center_x = (min_x + max_x) // 2

            # // is floor division.
            # It gives us an integer result.


            # Calculate the vertical centre of the hand boundary.

            center_y = (min_y + max_y) // 2


            # ------------------------------------------------
            # 5.9 CALCULATE THE TOP-LEFT CORNER OF THE SQUARE
            # ------------------------------------------------

            # Find half the side length of the square.

            half_side = side // 2

            # We know the centre and the side length.
            # We use half_side to calculate the top-left corner.


            # Move half the square's width to the left
            # from its centre.

            square_x = center_x - half_side


            # Move half the square's height upwards
            # from its centre.

            square_y = center_y - half_side

            # square_x and square_y together represent
            # the top-left position of our square.


            # ------------------------------------------------
            # 5.10 DRAW THE SQUARE AROUND THE HAND
            # ------------------------------------------------

            # Add extra space around the hand boundary.
            #
            # Padding means additional space between the hand
            # and the square's border.

            padding = 15

            cv2.rectangle(
                frame,

                # Top-left corner, expanded using padding.
                (square_x - padding, square_y - padding),

                # Bottom-right corner, also expanded using padding.
                (square_x + side + padding, square_y + side + padding),

                (0, 255, 255),  # Yellow colour in BGR format.

                2  # Thickness of the square's border.
            )

            # rectangle() draws a rectangle on the camera frame.
            #
            # Since the original width and height are equal,
            # adding the same padding to all sides preserves
            # the square shape.
            #
            # The square follows the hand because its position
            # is recalculated for every camera frame.


            # ------------------------------------------------
            # 5.11 DRAW THE 21 LANDMARK DOTS
            # ------------------------------------------------

            # Loop through the stored pixel coordinates.
            #
            # Each iteration gives us one x and y coordinate.

            for x, y in points:

                cv2.circle(
                    frame,
                    (x, y),
                    5,
                    color,
                    -1
                )

                # circle() draws a circle at a given position.
                #
                # frame:
                # The camera image on which we draw.
                #
                # (x, y):
                # Pixel position of the landmark.
                #
                # 5:
                # Radius of the circle in pixels.
                #
                # color:
                # Colour depends on the detected gesture.
                #
                # -1:
                # Fills the circle completely.
                #
                # This loop runs once for every landmark.
                # Therefore, we draw 21 dots for each detected hand.


    # ========================================================
    # 6. DISPLAY THE PROCESSED CAMERA FRAME
    # ========================================================

    cv2.imshow("Hand Tracking", frame)

    # imshow() displays the processed camera frame
    # in a window named "Hand Tracking".
    #
    # At this stage, the frame can contain:
    #
    # - The live camera feed.
    # - The Fire image overlay.
    # - The detected gesture name (when a hand is detected).
    # - The square surrounding the hand.
    # - The 21 hand landmark dots.


    # ========================================================
    # 7. CHECK WHETHER THE USER WANTS TO EXIT
    # ========================================================

    if cv2.waitKey(1) & 0xFF == ord("q"):

        break

    # waitKey(1):
    # Waits briefly for a keyboard input.
    #
    # & 0xFF:
    # Extracts the relevant 8-bit keyboard value.
    #
    # ord("q"):
    # Returns the numerical keyboard code for 'q'.
    #
    # If the user presses 'q', break stops the while loop.
    # Otherwise, the camera loop continues.


# ============================================================
# 8. CLEANUP
# ============================================================

# Release the resources used by the HandTracker.

tracker.close()

# close() releases the webcam and closes the MediaPipe detector.
#
# This is important because the webcam should not remain
# occupied after the program has finished.


# Close all OpenCV windows.

cv2.destroyAllWindows()

# This closes the windows created by OpenCV
# after the camera loop has ended.


# ============================================================
# END OF ALCHEMIA MAIN PROGRAM
# ============================================================