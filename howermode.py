import pygame
import random

# Initialize Pygame
pygame.init()

# Screen dimensions
WIDTH, HEIGHT = 800, 600
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("AI-Controlled Drone with Hover Mode")

# Colors
WHITE = (255, 255, 255)
BLUE = (0, 0, 255)
BLACK = (0, 0, 0)

# Clock for controlling frame rate
clock = pygame.time.Clock()

# Drone properties
drone_pos = [WIDTH // 2, HEIGHT // 2]
drone_size = 20
target_hover_height = HEIGHT // 2  # Target hover height
hover_tolerance = 5  # Acceptable height fluctuation
vertical_speed = 2  # Speed for vertical adjustment
ai_noise_factor = 1  # Random movement to simulate external disturbance

def draw_drone(position):
    pygame.draw.rect(screen, BLUE, (position[0] - drone_size // 2, position[1] - drone_size // 2, drone_size, drone_size))

# AI logic for hover mode
def ai_hover_control(position, target_height):
    noise = random.uniform(-ai_noise_factor, ai_noise_factor)  # Simulate external disturbance
    position[1] += noise

    # Adjust vertical position to maintain target height
    if position[1] < target_height - hover_tolerance:
        position[1] += vertical_speed
    elif position[1] > target_height + hover_tolerance:
        position[1] -= vertical_speed

    # Prevent drone from going out of bounds
    position[1] = max(drone_size // 2, min(position[1], HEIGHT - drone_size // 2))

# Main game loop
running = True
while running:
    screen.fill(WHITE)

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    # AI hover control logic
    ai_hover_control(drone_pos, target_hover_height)

    # Draw drone
    draw_drone(drone_pos)

    # Draw target hover line
    pygame.draw.line(screen, BLACK, (0, target_hover_height), (WIDTH, target_hover_height), 1)

    # Update display
    pygame.display.flip()

    # Cap the frame rate
    clock.tick(60)

# Quit Pygame
pygame.quit()
