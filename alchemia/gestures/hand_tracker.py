# ============================================================
# ALCHEMIA - HAND TRACKER
# ============================================================
# This file is responsible for:
#
# 1. Initializing the MediaPipe hand detection model.
# 2. Connecting to the webcam.
# 3. Capturing camera frames.
# 4. Preparing frames for MediaPipe.
# 5. Detecting hand landmarks.
# 6. Releasing the webcam and detector when finished.
#
# The HandTracker class handles all the camera and
# hand detection operations so that main.py does not
# need to contain all this implementation.
# ============================================================


# ============================================================
# 1. IMPORTING LIBRARIES
# ============================================================

import cv2

# OpenCV:
# Used to access the webcam, capture frames,
# flip images, and convert image colour formats.


import mediapipe as mp

# MediaPipe:
# Used for hand landmark detection.
#
# We use the alias 'mp' to access MediaPipe features.


from mediapipe.tasks.python.vision import (
    HandLandmarker,
    HandLandmarkerOptions,
    RunningMode
)

# HandLandmarker:
# The MediaPipe model responsible for detecting
# hand landmarks.
#
# HandLandmarkerOptions:
# Allows us to configure how the hand detection model works.
#
# RunningMode:
# Specifies how the model receives and processes images.
# We use VIDEO mode because we are processing camera frames
# continuously.


from mediapipe.tasks.python.core.base_options import BaseOptions

# BaseOptions:
# Provides basic configuration for the MediaPipe model.
#
# Here, we use it to specify the location of our
# hand_landmarker.task model file.


# ============================================================
# 2. CREATING THE HAND TRACKER CLASS
# ============================================================

class HandTracker:

    # A class is a blueprint that groups related data
    # and functions together.
    #
    # HandTracker manages everything related to:
    # - The webcam.
    # - The MediaPipe hand detector.
    # - Capturing and processing camera frames.
    #
    # Instead of writing all these operations in main.py,
    # we keep them organized inside this class.


    # ========================================================
    # 3. INITIALIZATION
    # ========================================================

    def __init__(self):
        """Create the MediaPipe video detector and open the default webcam."""

        # __init__() is a special method.
        #
        # It runs automatically whenever we create
        # an object of the HandTracker class.
        #
        # Example:
        # tracker = HandTracker()
        #
        # When this line executes, __init__() runs.
        #
        # self refers to the current object.
        # It allows us to store information that belongs
        # to this particular HandTracker object.


        # ----------------------------------------------------
        # 3.1 MEDIAPIPE MODEL CONFIGURATION
        # ----------------------------------------------------

        options = HandLandmarkerOptions(

            # base_options specifies the basic model settings.

            base_options=BaseOptions(

                # Tell MediaPipe where our trained
                # hand landmark detection model is located.

                model_asset_path="assets/models/hand_landmarker.task"
            ),

            # VIDEO mode:
            # We are processing a continuous sequence of
            # camera frames rather than one isolated image.
            #
            # This mode requires a timestamp for every frame.

            running_mode=RunningMode.VIDEO,

            # Maximum number of hands MediaPipe should detect.
            #
            # We currently want to track only ONE hand.

            num_hands=1,
        )

        # The options variable now contains all the
        # configuration required by our hand detector.


        # ----------------------------------------------------
        # 3.2 CREATE THE MEDIAPIPE HAND DETECTOR
        # ----------------------------------------------------

        self.detector = HandLandmarker.create_from_options(options)

        # create_from_options() creates the actual
        # MediaPipe hand detection model.
        #
        # self.detector stores that model inside our object.
        #
        # We use self because we need to access this detector
        # later from other methods, such as get_frame()
        # and close().


        # ----------------------------------------------------
        # 3.3 WEBCAM INITIALIZATION
        # ----------------------------------------------------

        self.cap = cv2.VideoCapture(0)

        # VideoCapture(0) attempts to open the default webcam.
        #
        # The number 0 usually represents the first available
        # camera connected to the computer.
        #
        # self.cap stores the webcam connection.
        #
        # We use self so that other methods in this class
        # can access the same camera connection.


        # ----------------------------------------------------
        # 3.4 INITIALIZE THE FRAME COUNTER
        # ----------------------------------------------------

        self.frame_count = 0

        # frame_count keeps track of how many camera frames
        # have been processed.
        #
        # We use this counter to generate timestamps
        # for MediaPipe's VIDEO running mode.
        #
        # It starts at zero and increases after every
        # successfully captured and processed frame.


    # ========================================================
    # 4. CAPTURE AND PROCESS A CAMERA FRAME
    # ========================================================

    def get_frame(self):
        """Capture a mirrored frame and return it with detected hand landmarks."""

        # This method captures a frame from the webcam
        # and sends it to MediaPipe for hand detection.
        #
        # It returns:
        # 1. The processed camera frame.
        # 2. The detected hand landmarks.


        # ----------------------------------------------------
        # 4.1 READ A FRAME FROM THE WEBCAM
        # ----------------------------------------------------

        ret, frame = self.cap.read()

        # cap.read() attempts to capture a frame.
        #
        # It returns TWO values:
        #
        # ret:
        # A Boolean value (True or False).
        # True means the frame was captured successfully.
        # False means the frame could not be captured.
        #
        # frame:
        # The actual image captured by the webcam.


        # ----------------------------------------------------
        # 4.2 CHECK WHETHER FRAME CAPTURE WAS SUCCESSFUL
        # ----------------------------------------------------

        if not ret:

            return None, None

            # If the camera fails to provide a frame,
            # return None for both values.
            #
            # None means that no valid frame or hand
            # landmark information is available.
            #
            # Returning two values keeps the return structure
            # consistent with the successful case.


        # ----------------------------------------------------
        # 4.3 FLIP THE CAMERA FRAME
        # ----------------------------------------------------

        frame = cv2.flip(frame, 1)

        # flip() mirrors the camera frame horizontally.
        #
        # The value 1 means horizontal flipping.
        #
        # This creates a mirror-like experience:
        # when we move our right hand, it appears to move
        # naturally in the same direction as our reflection.


        # ----------------------------------------------------
        # 4.4 CONVERT BGR TO RGB
        # ----------------------------------------------------

        rgb_frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)

        # OpenCV captures images in BGR colour format.
        #
        # BGR means:
        # Blue, Green, Red.
        #
        # MediaPipe expects the image in RGB format:
        # Red, Green, Blue.
        #
        # cvtColor() converts the image from BGR to RGB.
        #
        # We store the converted image in rgb_frame
        # instead of replacing the original frame.
        #
        # This allows us to keep the original BGR frame
        # for displaying and drawing with OpenCV.


        # ----------------------------------------------------
        # 4.5 CONVERT THE FRAME INTO A MEDIAPIPE IMAGE
        # ----------------------------------------------------

        mp_image = mp.Image(

            # Tell MediaPipe that the image uses RGB format.

            image_format=mp.ImageFormat.SRGB,

            # Provide the actual RGB image data.

            data=rgb_frame
        )

        # MediaPipe Tasks expects an mp.Image object.
        #
        # We therefore wrap our RGB image inside mp.Image
        # before passing it to the hand detection model.


        # ----------------------------------------------------
        # 4.6 DETECT HAND LANDMARKS
        # ----------------------------------------------------

        results = self.detector.detect_for_video(
            mp_image,
            self.frame_count * 33
        )

        # detect_for_video() processes the current image
        # and attempts to detect hand landmarks.
        #
        # It receives TWO arguments:
        #
        # 1. mp_image:
        #    The current camera frame in MediaPipe format.
        #
        # 2. self.frame_count * 33:
        #    The timestamp of the current frame in milliseconds.
        #
        # VIDEO mode requires timestamps to increase
        # as new frames are processed.
        #
        # Here, we approximate the time between frames
        # as 33 milliseconds.
        #
        # 1000 milliseconds / 33 milliseconds is approximately
        # 30 frames per second.
        #
        # results stores the detection output returned
        # by MediaPipe.


        # ----------------------------------------------------
        # 4.7 UPDATE THE FRAME COUNTER
        # ----------------------------------------------------

        self.frame_count += 1

        # Increase the frame counter by one.
        #
        # This ensures that the next camera frame receives
        # a later timestamp.
        #
        # += 1 is shorthand for:
        # self.frame_count = self.frame_count + 1


        # ----------------------------------------------------
        # 4.8 RETURN THE FRAME AND DETECTED LANDMARKS
        # ----------------------------------------------------

        return frame, results.hand_landmarks

        # Return TWO values to the main program:
        #
        # frame:
        # The horizontally flipped camera frame in BGR format.
        #
        # results.hand_landmarks:
        # The list of detected hand landmarks.
        #
        # Each detected hand contains 21 landmarks.
        #
        # If no hand is detected, the landmarks list is empty.
        #
        # main.py receives these values using:
        #
        # frame, hands = tracker.get_frame()


    # ========================================================
    # 5. RELEASE RESOURCES
    # ========================================================

    def close(self):
        """Release webcam and MediaPipe resources held by this tracker."""

        # This method is called when we want to stop
        # using the webcam and MediaPipe detector.


        # ----------------------------------------------------
        # 5.1 RELEASE THE WEBCAM
        # ----------------------------------------------------

        self.cap.release()

        # release() disconnects the webcam from our program.
        #
        # This is important because the camera should not
        # remain occupied after the program has finished.
        #
        # Other applications can then use the webcam.


        # ----------------------------------------------------
        # 5.2 CLOSE THE MEDIAPIPE DETECTOR
        # ----------------------------------------------------

        self.detector.close()

        # close() releases the resources used by
        # the MediaPipe hand detection model.
        #
        # This helps shut down the detector properly.


# ============================================================
# END OF HAND TRACKER
# ============================================================
