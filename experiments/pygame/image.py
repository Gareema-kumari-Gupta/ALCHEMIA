import pygame

WIDTH=800
HEIGHT=600
scale = 0.594

# 1. Initialize
pygame.init()

# 2. Create a window (width, height)
# screen = pygame.display.set_mode((0, 0),pygame.FULLSCREEN)  # fullscreen(do not use it is risky goes full screen or don't have option to close it. to close use Alt+F4)
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("My Game")
clock = pygame.time.Clock()

image = pygame.image.load("assets/images/butterfly.png").convert_alpha()
# cords = (400,600)

width, height = image.get_size()

# 4. Update game logic here
print("Image size:", image.get_size())
print("Image width:", width)
print("Image height:", height)

center = (width // 2, height // 2)
image_rect = image.get_rect(center=(center))

black_pixel = 0
non_black_pixel = []

for y in range(height):
    for x in range(width):
        color = image.get_at((x, y))
        red = color[0]
        green = color[1]
        blue = color[2]

        if red <= 50 or green <= 50 or blue <= 50:
            black_pixel += 1
        else:
            non_black_pixel.append((x, y))

print(f"number of black pixel in the image are {black_pixel}")
print(f"number of non black pixel are {(height*width)-black_pixel}")
print("-------------first 5 non-balck pixel are-----------------")
for i in range(5):
    print(f"{i} coordinate in the list: {non_black_pixel[i]}")

offset_x = (WIDTH - width * scale) / 2
offset_y = (HEIGHT - height * scale) / 2


running = True
while running:
    # 3. Horle events (clicks, keys, quit)
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    # 5. Draw everything
    screen.fill((0, 0, 0))  # black background

    # screen.blit(image,cords) image was placed at the right-bottom corner of the screen
    # screen.blit(image, image_rect)  # Draw the image at the specified coordinates

    for position in non_black_pixel:
        x, y = position
        new_x = x * scale + offset_x
        new_y = y * scale + offset_y

        pygame.draw.circle(screen, (255, 255, 255), (new_x, new_y), 2)

    # 6. Flip the display (actually show what you drew)
    pygame.display.flip()

pygame.quit()
