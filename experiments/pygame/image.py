"""Pygame experiment that reads image pixels and draws a particle version."""

# ============================================================
# ALCHEMIA - IMAGE TO PARTICLES EXPERIMENT
# ============================================================
# This experiment explores how an image can be broken down
# into individual pixels and reconstructed using circles.
#
# The purpose is to understand how we can eventually turn
# an elemental image into particles for ALCHEMIA.
#
# Current experiment:
# 1. Load a butterfly image.
# 2. Read its individual pixels.
# 3. Identify pixels based on their colour.
# 4. Store the coordinates of selected pixels.
# 5. Scale and centre those coordinates.
# 6. Draw circles at those positions using Pygame.
# ============================================================


# ============================================================
# 1. IMPORTING PYGAME
# ============================================================

import pygame

# Pygame:
# A Python library used for creating games and visual
# applications.
#
# We use it to create a window, load images, handle events,
# draw circles, and update the display.


# ============================================================
# 2. DEFINING WINDOW DIMENSIONS AND IMAGE SCALE
# ============================================================

WIDTH = 800
HEIGHT = 600

# WIDTH:
# The width of our Pygame window in pixels.
#
# HEIGHT:
# The height of our Pygame window in pixels.
#
# We use uppercase names because these values act
# as constants throughout this experiment.


scale = 0.594

# scale controls how large or small the image will appear
# when we convert its original pixel coordinates.
#
# 1.0  = original size.
# 0.5  = half the original size.
# 0.594 = 59.4% of the original size.
#
# We apply this value to the coordinates of every pixel.


# ============================================================
# 3. INITIALIZING PYGAME
# ============================================================

pygame.init()

# init() initializes all imported Pygame modules.
#
# This prepares Pygame for creating windows,
# loading images, drawing shapes, and handling events.


# ============================================================
# 4. CREATING THE PYGAME WINDOW
# ============================================================

# Create a window using the dimensions defined above.

screen = pygame.display.set_mode((WIDTH, HEIGHT))

# set_mode() creates the display window.
#
# It receives a tuple containing:
# (window_width, window_height)
#
# The resulting display surface is stored in screen.
#
# We use screen whenever we want to draw something
# inside the Pygame window.


# Fullscreen mode (not used):
#
# screen = pygame.display.set_mode((0, 0), pygame.FULLSCREEN)
#
# This creates a fullscreen window.
# We are keeping the normal window for easier testing
# and safer debugging.


# Set the title displayed at the top of the window.

pygame.display.set_caption("My Game")


# Create a clock object.

clock = pygame.time.Clock()

# Clock helps control the frame rate of a Pygame application.
#
# It can be used with clock.tick() to limit how many
# frames are processed per second.
#
# We have created the clock here, although this experiment
# does not currently use it inside the main loop.


# ============================================================
# 5. LOADING THE IMAGE
# ============================================================

image = pygame.image.load("assets/images/butterfly.jpg").convert_alpha()

# image.load() reads the butterfly image from the given path.
#
# convert_alpha() converts the image into a format suitable
# for Pygame while preserving its transparency information.
#
# This is useful when working with PNG images that have
# transparent backgrounds.
#
# The loaded image is stored in the variable image.


# ============================================================
# 6. GETTING THE IMAGE DIMENSIONS
# ============================================================

width, height = image.get_size()

# get_size() returns the image dimensions as a tuple:
# (width, height)
#
# We unpack the tuple into two separate variables.
#
# width stores the horizontal size of the image.
# height stores the vertical size of the image.


# Print image information in the terminal.

print("Image size:", image.get_size())
print("Image width:", width)
print("Image height:", height)

# These print statements help us inspect the image
# and understand its original dimensions.


# ============================================================
# 7. CALCULATING THE IMAGE CENTRE
# ============================================================

center = (width // 2, height // 2)

# Calculate the centre of the original image.
#
# width // 2:
# Half of the image width.
#
# height // 2:
# Half of the image height.
#
# // performs floor division and gives integer values.
#
# center is a tuple containing:
# (centre_x, centre_y)


# Get a rectangle representing the image's dimensions
# and position it using the calculated centre.

image_rect = image.get_rect(center=(center))

# get_rect() creates a rectangle with the same dimensions
# as the image.
#
# center=(center) tells Pygame to place the rectangle
# so that its centre matches our calculated centre.
#
# image_rect can be used later for positioning,
# collision detection, and moving the image.
#
# NOTE:
# This experiment currently draws individual circles,
# so image_rect is not being used in the drawing loop.


# ============================================================
# 8. INITIALIZING PIXEL STORAGE
# ============================================================

black_pixel = 0

# Counts how many pixels are classified as black
# by our current colour condition.
#
# It starts at zero because we have not inspected
# any pixels yet.


non_black_pixel = []

# Creates an empty list.
#
# We will store the coordinates of pixels that
# do not satisfy our black-pixel condition.
#
# Each stored entry will look like:
# (x_coordinate, y_coordinate)


# ============================================================
# 9. READING EVERY PIXEL IN THE IMAGE
# ============================================================

# An image is made up of individual pixels.
#
# We use two nested loops to visit every pixel:
#
# Outer loop:
# Moves through the image row by row (y-coordinate).
#
# Inner loop:
# Moves through every column in the current row
# (x-coordinate).

for y in range(height):

    for x in range(width):

        # ----------------------------------------------------
        # 9.1 GET THE COLOUR OF THE CURRENT PIXEL
        # ----------------------------------------------------

        color = image.get_at((x, y))

        # get_at() returns the colour of the pixel
        # at the specified coordinates.
        #
        # It returns colour information in RGBA format:
        #
        # R = Red
        # G = Green
        # B = Blue
        # A = Alpha (transparency)
        #
        # The coordinates are:
        # (x, y)

        # ----------------------------------------------------
        # 9.2 EXTRACT RGB COLOUR VALUES
        # ----------------------------------------------------

        red = color[0]
        green = color[1]
        blue = color[2]

        # Each colour channel generally has a value
        # between 0 and 255.
        #
        # 0   = no intensity of that colour.
        # 255 = maximum intensity of that colour.
        #
        # We extract the RGB values separately
        # so that we can examine the pixel's colour.

        # ----------------------------------------------------
        # 9.3 CLASSIFY THE PIXEL
        # ----------------------------------------------------

        if red <= 50 or green <= 50 or blue <= 50:

            black_pixel += 1

            # If ANY ONE of the RGB values is 50 or less,
            # this condition classifies the pixel as black.
            #
            # The or operator means that only one condition
            # needs to be True for the entire condition
            # to become True.
            #
            # Increase the black_pixel counter by one.

        else:

            non_black_pixel.append((x, y))

            # If none of the RGB values are 50 or less,
            # store this pixel's coordinates.
            #
            # append() adds a new item to the list.
            #
            # We store only the coordinates because we
            # want to use these positions later to draw
            # circles on the Pygame window.


# ============================================================
# 10. DISPLAY PIXEL COUNT INFORMATION
# ============================================================

print(f"number of black pixel in the image are {black_pixel}")

# Displays the number of pixels classified as black.


print(f"number of non black pixel are {(height * width) - black_pixel}")

# Calculates the remaining number of pixels by subtracting
# the black-pixel count from the total number of image pixels.
#
# Total image pixels = width * height.
#
# NOTE:
# This assumes every pixel was classified into one of
# the two groups.


print("-------------first 5 non-balck pixel are-----------------")

# Prints a heading before displaying sample coordinates.


for i in range(5):

    print(f"{i} coordinate in the list: {non_black_pixel[i]}")

# Display the first five coordinates stored in non_black_pixel.
#
# This helps us verify that pixel coordinates are being
# collected correctly.
#
# i represents the current list index.
#
# Lists use zero-based indexing:
# 0 = first element
# 1 = second element
# 2 = third element
# and so on.


# ============================================================
# 11. CALCULATING IMAGE POSITION OFFSETS
# ============================================================

offset_x = (WIDTH - width * scale) / 2

# Calculate the horizontal offset needed to centre
# the scaled image inside the Pygame window.
#
# width * scale:
# The scaled image width.
#
# WIDTH - width * scale:
# The remaining horizontal space in the window.
#
# Dividing by 2 distributes that space equally
# between the left and right sides.
#
# This ensures horizontal centring.


offset_y = (HEIGHT - height * scale) / 2

# Calculate the vertical offset using the same idea.
#
# This distributes the remaining vertical space
# equally between the top and bottom.
#
# Together, offset_x and offset_y position the
# scaled image at the centre of the window.


# ============================================================
# 12. MAIN PYGAME LOOP
# ============================================================

running = True

# Controls whether the Pygame application should continue.
#
# True means the application is running.
# We change it to False when the user closes the window.


while running:

    # --------------------------------------------------------
    # 12.1 HANDLE PYGAME EVENTS
    # --------------------------------------------------------

    for event in pygame.event.get():

        # pygame.event.get() collects events that have occurred.
        #
        # Examples:
        # - Closing the window.
        # - Pressing a key.
        # - Clicking the mouse.
        #
        # We loop through these events to check
        # whether the user wants to exit.

        if event.type == pygame.QUIT:

            running = False

            # pygame.QUIT is triggered when the user
            # clicks the window's close button.
            #
            # Setting running to False causes the
            # while loop to stop.

    # --------------------------------------------------------
    # 12.2 CLEAR THE SCREEN
    # --------------------------------------------------------

    screen.fill((0, 0, 0))

    # fill() colours the entire display surface.
    #
    # (0, 0, 0) represents black in RGB.
    #
    # We clear the previous frame before drawing again.
    #
    # This prevents old drawings from remaining
    # on the screen.

    # --------------------------------------------------------
    # 12.3 RECONSTRUCT THE IMAGE USING CIRCLES
    # --------------------------------------------------------

    # Loop through every stored non-black pixel coordinate.

    for position in non_black_pixel:

        x, y = position

        # Each position is a tuple:
        # (x_coordinate, y_coordinate)
        #
        # We unpack the tuple into two variables.
        #
        # x stores the original horizontal coordinate.
        # y stores the original vertical coordinate.

        # ----------------------------------------------------
        # 12.4 SCALE AND POSITION EACH PIXEL
        # ----------------------------------------------------

        new_x = x * scale + offset_x

        # Convert the original x-coordinate into its
        # new position inside the Pygame window.
        #
        # First, multiply by scale to resize the coordinate.
        #
        # Then, add offset_x to move it towards
        # the centre of the window.

        new_y = y * scale + offset_y

        # Apply the same transformation to the y-coordinate.
        #
        # Multiplying by scale resizes the vertical position.
        #
        # Adding offset_y centres the image vertically.
        #
        # Together, new_x and new_y represent the
        # transformed position of the original pixel.

        # ----------------------------------------------------
        # 12.5 DRAW A CIRCLE AT THE TRANSFORMED POSITION
        # ----------------------------------------------------

        pygame.draw.circle(screen, (255, 255, 255), (new_x, new_y), 2)

        # draw.circle() draws a circle on the display surface.
        #
        # screen:
        # The surface on which the circle is drawn.
        #
        # (255, 255, 255):
        # White colour in RGB format.
        #
        # (new_x, new_y):
        # The transformed pixel position.
        #
        # 2:
        # Radius of the circle in pixels.
        #
        # Each selected image pixel is represented
        # by a white circle.
        #
        # When all circles are drawn together,
        # they recreate the overall shape of the butterfly.

    # --------------------------------------------------------
    # 12.6 UPDATE THE DISPLAY
    # --------------------------------------------------------

    pygame.display.flip()

    # flip() updates the display window.
    #
    # All the drawing operations performed during
    # the current loop iteration become visible.
    #
    # Without updating the display, our drawings
    # would not appear on the screen.


# ============================================================
# 13. QUIT PYGAME
# ============================================================

pygame.quit()

# pygame.quit() shuts down the initialized Pygame modules.
#
# It is called after the main loop ends.
#
# This ensures that Pygame closes properly when
# the user exits the application.


# ============================================================
# END OF IMAGE TO PARTICLES EXPERIMENT
# ============================================================
