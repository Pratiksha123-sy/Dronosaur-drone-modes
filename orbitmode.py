import pygame
import math
import sys

# Initialize Pygame
pygame.init()

# Screen settings
WIDTH, HEIGHT = 800, 600
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Orbit Mode Simulation")

# Colors
BLACK = (0, 0, 0)
WHITE = (255, 255, 255)
RED = (255, 0, 0)

# Clock for controlling the frame rate
clock = pygame.time.Clock()

# Center point for orbit
center_x, center_y = WIDTH // 2, HEIGHT // 2

# Orbiting object properties
radius = 150 # Orbit radius in pixels
angle = 0# Initial angle in radians
speed = 0.01# Angular velocity (radians per frame)

# Main game loop
running = True
while running:
    # Handle events
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    # Clear the screen
    screen.fill(BLACK)

    # Draw the center point
    pygame.draw.circle(screen, WHITE, (center_x, center_y), 10)

    # Calculate the orbiting object's position
    orbit_x = center_x + radius * math.cos(angle)
    orbit_y = center_y + radius * math.sin(angle)

    # Draw the orbiting object
    pygame.draw.circle(screen, RED, (int(orbit_x), int(orbit_y)), 15)

    # Update the angle for the next frame
    angle += speed
    if angle > 2 * math.pi:  # Keep the angle within 0 to 2π for simplicity
        angle -= 2 * math.pi

    # Update the display
    pygame.display.flip()

    # Cap the frame rate
    clock.tick(60)

# Quit Pygame
pygame.quit()
sys.exit()
