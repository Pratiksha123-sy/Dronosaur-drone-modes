import pygame

# Initialize Pygame
pygame.init()

# Screen dimensions
WIDTH, HEIGHT = 800, 600
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Dolly Mode Example")

# Colors
WHITE = (255, 255, 255)
RED = (255, 0, 0)
BLACK = (0, 0, 0)

# Clock for controlling frame rate
clock = pygame.time.Clock()

# World properties
WORLD_WIDTH, WORLD_HEIGHT = 1600, 1200  # Larger than the screen
camera_x, camera_y = 0, 0  # Camera position in the world
camera_speed = 5  # Speed of the camera movement

# Player properties
player_size = 20
player_x, player_y = WORLD_WIDTH // 2, WORLD_HEIGHT // 2  # Initial player position
player_speed = 5  # Player movement speed

def draw_world():
    """Draw the background (world)."""
    screen.fill(WHITE)
    # Draw a grid to make movement more visible
    for x in range(0, WORLD_WIDTH, 50):
        pygame.draw.line(screen, BLACK, (x - camera_x, 0), (x - camera_x, WORLD_HEIGHT))
    for y in range(0, WORLD_HEIGHT, 50):
        pygame.draw.line(screen, BLACK, (0, y - camera_y), (WORLD_WIDTH, y - camera_y))

def draw_player():
    """Draw the player as a red rectangle in the world."""
    pygame.draw.rect(screen, RED, (player_x - camera_x, player_y - camera_y, player_size, player_size))

# Main game loop
running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    # Get pressed keys for player movement
    keys = pygame.key.get_pressed()
    if keys[pygame.K_UP]:
        player_y -= player_speed
    if keys[pygame.K_DOWN]:
        player_y += player_speed
    if keys[pygame.K_LEFT]:
        player_x -= player_speed
    if keys[pygame.K_RIGHT]:
        player_x += player_speed

    # Dolly mode: Camera smoothly follows the player
    camera_x = player_x - WIDTH // 2
    camera_y = player_y - HEIGHT // 2

    # Prevent the camera from going out of bounds
    camera_x = max(0, min(camera_x, WORLD_WIDTH - WIDTH))
    camera_y = max(0, min(camera_y, WORLD_HEIGHT - HEIGHT))

    # Draw everything
    draw_world()
    draw_player()

    # Update the display
    pygame.display.flip()

    # Cap the frame rate
    clock.tick(60)

# Quit Pygame
pygame.quit()
