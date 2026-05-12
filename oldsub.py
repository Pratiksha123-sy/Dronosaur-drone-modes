# import socket
# from pymavlink import mavutil

# class DroneControlSubscriber:
#     def __init__(self, listen_ip="0.0.0.0", listen_port=14550):
#         """
#         Initializes the Drone Control Subscriber.

#         Parameters:
#         listen_ip (str): IP address to listen for incoming messages (default: all interfaces).
#         listen_port (int): Port to listen for incoming MAVLink commands.
#         """
#         self.listen_ip = listen_ip
#         self.listen_port = listen_port

#         # Create a UDP socket to receive messages
#         self.sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
#         self.sock.bind((self.listen_ip, self.listen_port))
#         print(f"Listening for commands on {self.listen_ip}:{self.listen_port}")

#         # MAVLink connection for sending commands to the drone
#         self.mav_connection = mavutil.mavlink_connection('udp:127.0.0.1:14551')  # Replace with your local setup

#     def process_command(self, msg):
#         """
#         Process received commands and send appropriate MAVLink messages to the drone.

#         Parameters:
#         msg (bytes): The received command packet.
#         """
#         try:
#             # Decode the incoming MAVLink message
#             mav_msg = mavutil.mavlink.decode(msg)
#             command = mav_msg.command
#             param1 = mav_msg.param1

#             print(f"Received Command: {command}, Param1: {param1}")

#             # Handle specific commands
#             if command == mavutil.mavlink.MAV_CMD_DO_SET_MODE:
#                 print("Switching to Bird's Eye view...")
#             elif command == mavutil.mavlink.MAV_CMD_NAV_LOITER_UNLIM:
#                 print("Switching to Hover mode...")
#             elif command == mavutil.mavlink.MAV_CMD_DO_FOLLOW:
#                 print("Switching to Follow Me mode...")
#             elif command == mavutil.mavlink.MAV_CMD_DO_ORBIT:
#                 print(f"Starting Orbit mode with radius {param1}m...")
#             elif command == mavutil.mavlink.MAV_CMD_DO_SET_CAMERA_ZOOM:
#                 print(f"Setting camera zoom level to {param1}...")
#             elif command == mavutil.mavlink.MAV_CMD_USER_1:
#                 print("Executing custom command...")
#             elif command == mavutil.mavlink.MAV_CMD_DO_CONTROL_VIDEO:
#                 print("Starting Dolly Zoom effect...")
#             else:
#                 print("Unknown command received.")

#         except Exception as e:
#             print(f"Failed to process command: {e}")

#     def listen(self):
#         """
#         Listens for incoming MAVLink commands and processes them.
#         """
#         try:
#             while True:
#                 # Receive data from the publisher
#                 data, addr = self.sock.recvfrom(1024)  # 1024 bytes buffer size
#                 print(f"Command received from {addr}")
#                 self.process_command(data)

#         except KeyboardInterrupt:
#             print("\nProcess interrupted by user.")

#         finally:
#             self.close()

#     def close(self):
#         """Closes the socket and MAVLink connection."""
#         self.sock.close()
#         self.mav_connection.close()
#         print("Subscriber connection closed.")

# if __name__ == "__main__":
#     subscriber = DroneControlSubscriber()

#     # Start listening for commands
#     subscriber.listen()
import pygame
import time
from pymavlink import mavutil
import math

# Initialize pygame
pygame.init()

# Define the screen size and initialize pygame display
screen = pygame.display.set_mode((600, 400))
pygame.display.set_caption("Drone Control Interface")

# Drone control commands
def arm_drone(master):
    print("Arming drone...")
    master.mav.command_long_send(
        master.target_system,
        master.target_component,
        mavutil.mavlink.MAV_CMD_COMPONENT_ARM_DISARM,
        0,
        1, 0, 0, 0, 0, 0, 0
    )
    print("Drone armed.")

def takeoff_drone(master, altitude):
    print(f"Taking off to {altitude} meters...")
    master.mav.command_long_send(
        master.target_system,
        master.target_component,
        mavutil.mavlink.MAV_CMD_NAV_TAKEOFF,
        0,
        0, 0, 0, 0, 0, 0, altitude
    )
    print("Takeoff command sent.")

def land_drone(master):
    print("Landing drone...")
    master.mav.command_long_send(
        master.target_system,
        master.target_component,
        mavutil.mavlink.MAV_CMD_NAV_LAND,
        0,
        0, 0, 0, 0, 0, 0, 0
    )
    print("Landing command sent.")

def hover_mode(master):
    print("Switching to hover mode...")
    master.mav.set_position_target_local_ned_send(
        0,
        master.target_system,
        master.target_component,
        mavutil.mavlink.MAV_FRAME_LOCAL_NED,
        0b0000111111111000,
        0, 0, -10, 0, 0, 0, 0, 0, 0, 0, 0
    )
    print("Hover mode activated.")

def orbit_mode(master, radius, altitude):
    print(f"Activating orbit mode with radius {radius} meters...")
    for angle in range(0, 360, 10):
        x = radius * math.cos(math.radians(angle))
        y = radius * math.sin(math.radians(angle))
        master.mav.set_position_target_local_ned_send(
            0,
            master.target_system,
            master.target_component,
            mavutil.mavlink.MAV_FRAME_LOCAL_NED,
            0b0000111111111000,
            x, y, -altitude, 0, 0, 0, 0, 0, 0, 0, 0
        )
        time.sleep(0.5)
    print("Orbit mode complete.")

def dolly_mode(master, direction, speed):
    print(f"Activating dolly mode in direction {direction} at speed {speed}...")
    vx = speed if direction == "forward" else -speed
    master.mav.set_position_target_local_ned_send(
        0,
        master.target_system,
        master.target_component,
        mavutil.mavlink.MAV_FRAME_LOCAL_NED,
        0b0000111111111000,
        0, 0, 0, vx, 0, 0, 0, 0, 0, 0, 0
    )
    print("Dolly mode activated.")

def birds_eye_mode(master, altitude):
    print(f"Activating bird's-eye mode at altitude {altitude} meters...")
    master.mav.set_position_target_local_ned_send(
        0,
        master.target_system,
        master.target_component,
        mavutil.mavlink.MAV_FRAME_LOCAL_NED,
        0b0000111111111000,
        0, 0, -altitude, 0, 0, 0, 0, 0, 0, 0, 0
    )
    print("Bird's-eye mode activated.")

def zoom_out_mode(master, step, duration):
    print("Activating zoom-out mode...")
    for i in range(1, step + 1):
        master.mav.set_position_target_local_ned_send(
            0,
            master.target_system,
            master.target_component,
            mavutil.mavlink.MAV_FRAME_LOCAL_NED,
            0b0000111111111000,
            0, 0, -i, 0, 0, 0, 0, 0, 0, 0, 0
        )
        time.sleep(duration)
    print("Zoom-out mode complete.")

def follow_me_mode(master, target_lat, target_lon, target_alt):
    print(f"Activating follow-me mode to lat {target_lat}, lon {target_lon}, alt {target_alt}...")
    master.mav.command_long_send(
        master.target_system,
        master.target_component,
        mavutil.mavlink.MAV_CMD_DO_REPOSITION,
        0,
        0, 0, 0, 0, target_lat, target_lon, target_alt
    )
    print("Follow-me mode activated.")

# Main function
def main():
    connection_string = "udp:127.0.0.1:14550"  # Change as needed
    master = mavutil.mavlink_connection(connection_string)

    # Wait for heartbeat
    print("Waiting for heartbeat...")
    master.wait_heartbeat()
    print(f"Heartbeat received from system {master.target_system} component {master.target_component}")

    # Pygame main loop
    running = True
    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False

        # Keyboard controls
        keys = pygame.key.get_pressed()
        if keys[pygame.K_t]:
            arm_drone(master)
            takeoff_drone(master, 10)  # Take off to 10 meters
        elif keys[pygame.K_h]:
            hover_mode(master)
        elif keys[pygame.K_o]:
            orbit_mode(master, 5, 10)  # Orbit with a radius of 5 meters at 10 meters altitude
        elif keys[pygame.K_d]:
            dolly_mode(master, "forward", 1)  # Move forward at 1 m/s
        elif keys[pygame.K_b]:
            birds_eye_mode(master, 15)  # Bird's-eye view at 15 meters altitude``
        elif keys[pygame.K_z]:
            zoom_out_mode(master, 10, 1)  # Zoom out stepwise for 10 steps
        elif keys[pygame.K_f]:
            follow_me_mode(master, 47.397742, 8.545594, 10)  # Replace with your GPS coordinates
        elif keys[pygame.K_l]:
            land_drone(master)

    print("Exiting program...")
    master.close()
    pygame.quit()

if __name__ == "__main__":
    main()
