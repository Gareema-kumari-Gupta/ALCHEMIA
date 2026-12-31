"""Pygame experiment for drawing and animating a simple fire effect."""

import pygame
import sys 
import math

def Fire(start_x, start_y):
    global visibility, color, base_radius, amplitude, frequency, text, transparency
    visibility = True
    color = (255, 0, 0)  # Change color to red when '1' is pressed
    base_radius = 50
    amplitude = 10
    frequency = 0.008
    text = font.render("FIRE", True, (255, 255, 255))
    transparency = pygame.Surface((width, height), pygame.SRCALPHA)  # Create a transparent surface

def Water(start_x, start_y ):
    global visibility, color, base_radius, amplitude, frequency, text, transparency
    visibility = True
    color = (0, 0, 255)  # Change color to blue when '2' is pressed
    base_radius = 35
    amplitude = 10
    frequency = 0.003
    text = font.render("WATER", True, (255, 255, 255))
    transparency = pygame.Surface((width, height), pygame.SRCALPHA)  # Create a transparent surface

def Air(start_x, start_y):
    global visibility, color, base_radius, amplitude, frequency, text, transparency
    visibility = True
    color = (0, 255, 0)  # Change color to green when '3' is pressed
    base_radius = 25
    amplitude = 10
    frequency = 0.012
    text = font.render("AIR", True, (255, 255, 255))
    transparency = pygame.Surface((width, height), pygame.SRCALPHA)  # Create a transparent surface

def outer_circle(start_x, start_y, r):
    pygame.draw.circle(transparency, color + (35,), (start_x, start_y), r+40)  # Draw on the transparent surface with alpha
    screen.blit(transparency, (0, 0))

pygame.init()

width, height = 800, 600

screen = pygame.display.set_mode((width, height)) 
pygame.display.set_caption("Disappear")
clock = pygame.time.Clock()

start_x , start_y = width // 2, height // 2  # to get the shape in the middle of the screen 
speed = 5

visibility = False # to make the shape invisible at the start
font = pygame.font.Font(None, 40)

color = (255, 255, 255)
r = 0
text = font.render("START", True, (255, 255, 255))
base_radius = 0
amplitude = 0
frequency = 0
transparency = pygame.Surface((width, height), pygame.SRCALPHA)

while True:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()
        
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_0:
                visibility = False  # Toggle visibility when spacebar is pressed
                text = font.render("RESET", True, (255, 255, 255))
            elif event.key == pygame.K_1:
                Fire(start_x, start_y)
            elif event.key == pygame.K_2:
                Water(start_x, start_y)
            elif event.key == pygame.K_3:
                Air(start_x, start_y)

    mouse_x, mouse_y = pygame.mouse.get_pos() # to get the position of the cursor
    mouse_x = max(50, min(width - 50, mouse_x))
    mouse_y = max(50, min(height - 50, mouse_y))

    # to get calcukate the distance between the cursor and shape 

    dx = mouse_x - start_x 
    dy = mouse_y - start_y

    distance = math.hypot(dx, dy)

    # shape starts moving towards the cursor 

    if distance > speed:
        start_x += dx / distance * speed
        start_y += dy / distance * speed
    else:
        start_x, start_y = mouse_x, mouse_y

    screen.fill((0, 0, 0))  # black background
    transparency.fill((0, 0, 0, 0))

    if visibility:
        r = int(base_radius + amplitude * math.sin(frequency * pygame.time.get_ticks()))
        outer_circle(start_x, start_y, r)
        screen.blit(transparency, (0, 0))


    screen.blit(text,(20,20))

    pygame.display.flip()
    clock.tick(60)

