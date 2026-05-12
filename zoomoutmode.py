import pygame
import sys

# Initialize Pygame
pygame.init()

# Screen settings
WIDTH, HEIGHT = 800, 600
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Zoom Out Mode")

# Colors
BLACK = (0, 0, 0)
WHITE = (255, 255, 255)
RED = (255, 0, 0)

# Clock to control the frame rate
clock = pygame.time.Clock()

# Object properties
object_rect = pygame.Rect(350, 250, 100, 100)  # Initial position and size of the object
scale = 2.0  # Initial scale factor
scale_step = 0.01  # How much the scale decreases per frame
min_scale = 0.1  # Minimum scale factor to prevent disappearing

# Main game loop
running = True
while running:
    # Handle events
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    # Clear the screen
    screen.fill(BLACK)

    # Scale down the object
    if scale > min_scale:
        scale -= scale_step

    # Calculate the new size and position
    new_width = int(object_rect.width * scale)
    new_height = int(object_rect.height * scale)
    new_x = int(WIDTH // 2 - new_width // 2)
    new_y = int(HEIGHT // 2 - new_height // 2)

    # Draw the zooming-out object (rectangle in this case)
    pygame.draw.rect(screen, RED, (new_x, new_y, new_width, new_height))

    # Draw a reference background grid for context
    for x in range(0, WIDTH, 50):
        pygame.draw.line(screen, WHITE, (x, 0), (x, HEIGHT), 1)
    for y in range(0, HEIGHT, 50):
        pygame.draw.line(screen, WHITE, (0, y), (WIDTH, y), 1)

    # Update the display
    pygame.display.flip()

    # Cap the frame rate
    clock.tick(60)

# Quit Pygame
pygame.quit()
sys.exit()
