"""Pygame experiment for spawning and updating element-colored particles."""

import pygame
import math
import random

pygame.init()

base_radius, amplitude, frequency
base_radius = 50
amplitude = 10
frequency = 0.008

# 2. Create a window (width, height)
#screen = pygame.display.set_mode((0, 0),pygame.FULLSCREEN)  # fullscreen(do not use it is risky goes full screen and don't have option to close it. to close use Alt+F4)
screen = pygame.display.set_mode((800,600))
pygame.display.set_caption("My Game")
clock = pygame.time.Clock()

start_x , start_y = 400, 500
velocity = -3
initially = 500

running = True
while running:
    # 3. Handle events (clicks, keys, quit)
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

   
    start_y += velocity

    if start_y <= 0:
        start_y = initially  # Reset to the bottom of the screen
        velocity = -3  # Reset velocity

    # 5. Draw everything
    screen.fill((0, 0, 0))  # black background
        
    r = int(base_radius + amplitude * math.sin(frequency * pygame.time.get_ticks()))
    pygame.draw.circle(screen, (255, 165, 0), (start_x, start_y), r)  # orange circle
    pygame.display.flip()
        
    # 7. Limit to 60 FPS
    clock.tick(60)

pygame.quit()
