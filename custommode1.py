import pygame
import threading
import time
import speech_recognition as sr
from djitellopy import Tello

# Initialize pygame
pygame.init()

# Screen dimensions
SCREEN_WIDTH, SCREEN_HEIGHT = 800, 600
screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
pygame.display.set_caption("Voice-Controlled Drone")

# Colors
BLACK = (0, 0, 0)
WHITE = (255, 255, 255)
GREEN = (0, 255, 0)
RED = (255, 0, 0)

# Font
font = pygame.font.Font(None, 36)

# Drone setup
drone = Tello()
drone.connect()

# Speech recognition
recognizer = sr.Recognizer()

# Flags
running = True
drone_commands = []
status_message = "Drone Ready"

# Function to listen for voice commands
def listen_for_commands():
    global status_message
    with sr.Microphone() as source:
        while running:
            try:
                status_message = "Listening for commands..."
                audio = recognizer.listen(source)
                command = recognizer.recognize_google(audio).lower()
                drone_commands.append(command)
                status_message = f"Command: {command}"
            except sr.UnknownValueError:
                status_message = "Could not understand the command"
            except sr.RequestError:
                status_message = "Error with the speech recognition service"

# Function to execute drone commands
def execute_commands():
    global drone_commands, status_message
    while running:
        if drone_commands:
            command = drone_commands.pop(0)
            if "take off" in command:
                drone.takeoff()
                status_message = "Drone taking off"
            elif "land" in command:
                drone.land()
                status_message = "Drone landing"
            elif "forward" in command:
                drone.move_forward(30)
                status_message = "Moving forward"
            elif "backward" in command:
                drone.move_back(30)
                status_message = "Moving backward"
            elif "left" in command:
                drone.move_left(30)
                status_message = "Moving left"
            elif "right" in command:
                drone.move_right(30)
                status_message = "Moving right"
            elif "up" in command:
                drone.move_up(30)
                status_message = "Moving up"
            elif "down" in command:
                drone.move_down(30)
                status_message = "Moving down"
            else:
                status_message = f"Unknown command: {command}"
        time.sleep(0.1)

# Start threads for voice control
listener_thread = threading.Thread(target=listen_for_commands, daemon=True)
executor_thread = threading.Thread(target=execute_commands, daemon=True)

listener_thread.start()
executor_thread.start()

# Main pygame loop
while running:
    screen.fill(BLACK)

    # Event handling
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
            drone.land()

    # Render status
    status_text = font.render(status_message, True, WHITE)
    screen.blit(status_text, (20, 20))

    # Draw a "drone" (simple rectangle as a placeholder)
    pygame.draw.rect(screen, GREEN, (SCREEN_WIDTH // 2 - 50, SCREEN_HEIGHT // 2 - 50, 100, 100))

    # Update display
    pygame.display.flip()

# Clean up
pygame.quit()
drone.end()
