"""Basic Pygame window experiment for shapes and frame timing."""

import pygame

pygame.init()

screen = pygame.display.set_mode((800, 600))
pygame.display.set_caption("ALCHEMIA - Fire Image")

fire = pygame.image.load("assets/images/fire.jpg")

fire = pygame.transform.smoothscale(fire, (800, 600))

print("New image size:", fire.get_size())
print("Image loaded successfully!")
print("Image size:", fire.get_size())
print("Image size:", fire.get_size())

running = True

while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    screen.fill((20, 20, 20))
    screen.blit(fire, (0, 0))

    pygame.display.flip()

pygame.quit()
