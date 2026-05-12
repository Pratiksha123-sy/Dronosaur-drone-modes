# import socket
# import pygame
# from pymavlink import mavutil
# import importlib
# # Raspberry Pi's IP and port
# HOST = "0.0.0.0"  # Change to your Pi's actual IP
# PORT = 6000

# # Initialize Pygame for keyboard control
# pygame.init()
# screen = pygame.display.set_mode((400, 300))

# # Connect to MAVLink (Replace with your drone's connection string)
# drone = mavutil.mavlink_connection('udp:127.0.0.1:14550')



# def send_mavlink_command(command):
#     """Send a MAVLink command to the drone based on received commands."""
#     if command == "TAKEOFF":
#         drone.mav.command_long_send(
#             drone.target_system, drone.target_component,
#             mavutil.mavlink.MAV_CMD_NAV_TAKEOFF, 0,
#             0, 0, 0, 0, 0, 0, 10  # 10m takeoff altitude
#         )
#     if command == "LAND":
#         drone.mav.command_long_send(
#             drone.target_system, drone.target_component,
#             mavutil.mavlink.MAV_CMD_NAV_LAND, 0,
#             0, 0, 0, 0, 0, 0, 0
#         )
#     if command == "ORBIT_MODE":
#         print("Executing Orbit Mode...") 
#         orbitmode = importlib.import_module("orbitmode")
#          # Implement orbit logic
#     if command == "HOVER_MODE":
#         print("Executing Hover Mode...")
#         howermode = importlib.import_module("howermode")  # Implement hover logic
#     if command == "DOLLY_MODE":
#         print("Executing Dolly Mode...") 
#         dollymode = importlib.import_module("dollymode")
#          # Implement dolly logic
#     if command == "FOLLOW_ME_MODE":
#         print("Executing Follow Me Mode...") 
#         followme = importlib.import_module("followme") # Implement follow logic
#     if command == "CUSTOM_MODE":
#         print("Executing Custom Mode...") 
#         custommode = importlib.import_module("custommode ") # Implement custom logic
#     if command == "BIRDS_EYE_MODE":
#         print("Executing Bird's Eye Mode...") 
#         birdseye = importlib.import_module("birdseye") 
#          # Implement bird's eye logic
#     else:
#         print("Unknown command received!")

# def start_server():
#     """Start the server to receive commands from Publisher."""
#     server_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
#     server_socket.bind((HOST, PORT))
#     server_socket.listen(5)
#     print(f"Listening for commands on {HOST}:{PORT}")

#     while True:
#         client_socket, addr = server_socket.accept()
#         print(f"Connection received from {addr}")

#         command = client_socket.recv(1024).decode()
#         print(f"Received command: {command}")

#         send_mavlink_command(command)

#         client_socket.close()

# # Start the subscriber server
# if __name__ == "__main__":
#     start_server()


# running = True
# while running:
#     for event in pygame.event.get():
#         if event.type == pygame.QUIT:
#             running = False
import socket
import pygame
import subprocess
from pymavlink import mavutil
import importlib

# Automatically get the laptop's local IP address
def get_local_ip():
    """Fetches the local IP address of the system on the current Wi-Fi network."""
    try:
        s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
        s.connect(("8.8.8.8", 80))  # Google's public DNS
        local_ip = s.getsockname()[0]
        s.close()
        return local_ip
    except Exception as e:
        print(f"Error getting local IP: {e}")
        return "127.0.0.1"  # Fallback to localhost

# Get the IP dynamically
HOST = get_local_ip()
PORT = 6000  # Change if needed

# Initialize Pygame for keyboard control
pygame.init()
screen = pygame.display.set_mode((400, 300))

# Connect to MAVLink dynamically
MAVLINK_PORT = 14550  # Default MAVLink port, change if needed
drone = mavutil.mavlink_connection(f'udp:{HOST}:{MAVLINK_PORT}')

def send_mavlink_command(command):
    """Send a MAVLink command to the drone based on received commands."""
    if command == "TAKEOFF":
        drone.mav.command_long_send(
            drone.target_system, drone.target_component,
            mavutil.mavlink.MAV_CMD_NAV_TAKEOFF, 0,
            0, 0, 0, 0, 0, 0, 10  # 10m takeoff altitude
        )
    elif command == "LAND":
        drone.mav.command_long_send(
            drone.target_system, drone.target_component,
            mavutil.mavlink.MAV_CMD_NAV_LAND, 0,
            0, 0, 0, 0, 0, 0, 0
        )
    elif command == "ORBIT_MODE":
        print("Executing Orbit Mode...")
        orbitmode = importlib.import_module("orbitmode")
    elif command == "HOVER_MODE":
        print("Executing Hover Mode...")
        hovermode = importlib.import_module("hovermode")
    elif command == "DOLLY_MODE":
        print("Executing Dolly Mode...")
        dollymode = importlib.import_module("dollymode")
    elif command == "FOLLOW_ME_MODE":
        print("Executing Follow Me Mode...")
        followme = importlib.import_module("followme")
    elif command == "CUSTOM_MODE":
        print("Executing Custom Mode...")
        custommode = importlib.import_module("custommode")
    elif command == "BIRDS_EYE_MODE":
        print("Executing Bird's Eye Mode...")
        birdseye = importlib.import_module("birdseye")
    else:
        print("Unknown command received!")

def start_server():
    """Start the server dynamically on the detected local IP."""
    print(f"Wi-Fi detected! Starting server on {HOST}:{PORT}...")
    
    server_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    server_socket.bind((HOST, PORT))
    server_socket.listen(5)
    print(f"Listening for commands on {HOST}:{PORT}")

    while True:
        client_socket, addr = server_socket.accept()
        print(f"Connection received from {addr}")

        command = client_socket.recv(1024).decode()
        print(f"Received command: {command}")

        send_mavlink_command(command)
        client_socket.close()

# Start the subscriber server
if __name__ == "__main__":
    start_server()

running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
