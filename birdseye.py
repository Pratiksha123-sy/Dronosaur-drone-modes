import pygame
import sys

# Initialize Pygame
pygame.init()

# Screen dimensions
SCREEN_WIDTH, SCREEN_HEIGHT = 800, 600
screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
pygame.display.set_caption("Bird's Eye Mode in Pygame")

# Colors
WHITE = (255, 255, 255)
GREEN = (0, 255, 0)
BLUE = (0, 0, 255)
RED = (255, 0, 0)

# Clock for frame rate
clock = pygame.time.Clock()

# Game world dimensions (grid size)
WORLD_WIDTH, WORLD_HEIGHT = 1600, 1200  # Larger than the screen
TILE_SIZE = 40  # Size of each tile

# Camera position
camera_x, camera_y = 0, 0

# Player setup
player = pygame.Rect(400, 300, 40, 40)  # Starting at the center of the screen
player_speed = 5

# Obstacles (random example)
obstacles = [
    pygame.Rect(200, 200, TILE_SIZE, TILE_SIZE),
    pygame.Rect(600, 400, TILE_SIZE, TILE_SIZE),
    pygame.Rect(800, 800, TILE_SIZE, TILE_SIZE),
]

# Draw the game world
def draw_world():
    # Draw the grid
    for x in range(0, WORLD_WIDTH, TILE_SIZE):
        for y in range(0, WORLD_HEIGHT, TILE_SIZE):
            rect = pygame.Rect(x - camera_x, y - camera_y, TILE_SIZE, TILE_SIZE)
            pygame.draw.rect(screen, GREEN, rect, 1)

    # Draw obstacles
    for obstacle in obstacles:
        rect = pygame.Rect(
            obstacle.x - camera_x, obstacle.y - camera_y, obstacle.width, obstacle.height
        )
        pygame.draw.rect(screen, RED, rect)

    # Draw player
    pygame.draw.rect(screen, BLUE, player)

# Main game loop
while True:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()

    # Movement keys
    keys = pygame.key.get_pressed()
    if keys[pygame.K_w]:  # Move up
        player.y -= player_speed
    if keys[pygame.K_s]:  # Move down
        player.y += player_speed
    if keys[pygame.K_a]:  # Move left
        player.x -= player_speed
    if keys[pygame.K_d]:  # Move right
        player.x += player_speed

    # Camera follows the player
    camera_x = player.x - SCREEN_WIDTH // 2
    camera_y = player.y - SCREEN_HEIGHT // 2

    # Clamp camera to game world boundaries
    camera_x = max(0, min(camera_x, WORLD_WIDTH - SCREEN_WIDTH))
    camera_y = max(0, min(camera_y, WORLD_HEIGHT - SCREEN_HEIGHT))

    # Fill screen with background color
    screen.fill(WHITE)

    # Draw the world
    draw_world()

    # Update the display
    pygame.display.flip()

    # Cap the frame rate
    clock.tick(60)
