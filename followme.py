import pygame
import math

# Initialize Pygame
pygame.init()

# Screen dimensions
WIDTH, HEIGHT = 800, 600
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("AI Drone Follow Me Mode")

# Colors
WHITE = (255, 255, 255)
BLUE = (0, 0, 255)  # Drone color
GREEN = (0, 255, 0)  # Target color

# Clock for controlling frame rate
clock = pygame.time.Clock()

# Player (Target) properties
player_pos = [WIDTH // 2, HEIGHT // 2]  # Start in the center
player_speed = 5  # Movement speed
player_size = 20

# Drone properties
drone_pos = [100, 100]  # Drone starts in the top-left corner
drone_speed = 3  # Drone movement speed
drone_size = 20
follow_distance = 50  # Minimum distance the drone maintains from the player

def draw_player():
    """Draw the player as a green circle."""
    pygame.draw.circle(screen, GREEN, (int(player_pos[0]), int(player_pos[1])), player_size // 2)

def draw_drone():
    """Draw the drone as a blue circle."""
    pygame.draw.circle(screen, BLUE, (int(drone_pos[0]), int(drone_pos[1])), drone_size // 2)

def ai_follow_logic(drone_pos, target_pos, follow_distance):
    """
    Move the drone toward the target while maintaining a minimum follow distance.
    """
    dx = target_pos[0] - drone_pos[0]
    dy = target_pos[1] - drone_pos[1]
    distance = math.sqrt(dx ** 2 + dy ** 2)

    if distance > follow_distance:  # Only move if the drone is outside the follow distance
        # Normalize direction and move drone toward the target
        direction_x = dx / distance
        direction_y = dy / distance
        drone_pos[0] += direction_x * drone_speed
        drone_pos[1] += direction_y * drone_speed

# Main game loop
running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    # Player movement controls
    keys = pygame.key.get_pressed()
    if keys[pygame.K_UP]:
        player_pos[1] -= player_speed
    if keys[pygame.K_DOWN]:
        player_pos[1] += player_speed
    if keys[pygame.K_LEFT]:
        player_pos[0] -= player_speed
    if keys[pygame.K_RIGHT]:
        player_pos[0] += player_speed

    # AI follow logic for the drone
    ai_follow_logic(drone_pos, player_pos, follow_distance)

    # Drawing the scene
    screen.fill(WHITE)
    draw_player()
    draw_drone()

    # Update the display
    pygame.display.flip()

    # Cap the frame rate
    clock.tick(60)

# Quit Pygame
pygame.quit()
