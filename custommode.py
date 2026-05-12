import pygame
import random
import math

# Initialize Pygame
pygame.init()

# Screen dimensions
SCREEN_WIDTH = 800
SCREEN_HEIGHT = 600

# Colors
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
RED = (255, 0, 0)
BLUE = (0, 0, 255)

# Initialize screen
screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
pygame.display.set_caption("AI Drone Simulation")

# Drone class
class Drone:
    def __init__(self, x, y, speed):
        self.x = x
        self.y = y
        self.speed = speed
        self.size = 10
        self.color = BLUE
        self.target = None

    def move_towards_target(self):
        if self.target:
            # Calculate the direction vector to the target
            dx = self.target[0] - self.x
            dy = self.target[1] - self.y
            distance = math.sqrt(dx**2 + dy**2)
            if distance > 0:
                # Normalize the direction vector and move towards the target
                self.x += (dx / distance) * self.speed
                self.y += (dy / distance) * self.speed

    def random_movement(self):
        # Randomly change direction every frame
        self.x += random.choice([-1, 0, 1]) * self.speed
        self.y += random.choice([-1, 0, 1]) * self.speed
        # Keep the drone within screen bounds
        self.x = max(self.size, min(SCREEN_WIDTH - self.size, self.x))
        self.y = max(self.size, min(SCREEN_HEIGHT - self.size, self.y))

    def draw(self, screen):
        pygame.draw.circle(screen, self.color, (int(self.x), int(self.y)), self.size)

# Initialize the drone
drone = Drone(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2, speed=2)

# Game loop
running = True
clock = pygame.time.Clock()
custom_mode = "move_towards_target"  # Default mode

while running:
    screen.fill(WHITE)

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

        # Switch modes or set target on mouse click
        if event.type == pygame.MOUSEBUTTONDOWN:
            if event.button == 1:  # Left click sets the target
                drone.target = event.pos
            elif event.button == 3:  # Right click switches mode
                custom_mode = (
                    "random_movement"
                    if custom_mode == "move_towards_target"
                    else "move_towards_target"
                )

    # Update drone behavior based on the custom mode
    if custom_mode == "move_towards_target":
        drone.move_towards_target()
    elif custom_mode == "random_movement":
        drone.random_movement()

    # Draw the target
    if drone.target:
        pygame.draw.circle(screen, RED, (int(drone.target[0]), int(drone.target[1])), 5)

    # Draw the drone
    drone.draw(screen)

    # Update the display
    pygame.display.flip()
    clock.tick(60)

# Quit Pygame
pygame.quit()
