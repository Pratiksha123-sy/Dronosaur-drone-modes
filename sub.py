# from pymavlink import mavutil
# import time

# # Connect to the drone (MAVLink)
# connection_string = "udp:192.168.1.100:14550"  # Subscriber IP and port
# master = mavutil.mavlink_connection(connection_string)

# # Wait for a heartbeat to confirm the connection
# try:
#     master.wait_heartbeat(timeout=5)  # Wait for heartbeat, 5 seconds timeout
#     print("Subscriber connected.")
# except Exception as e:
#     print(f"Failed to connect or receive heartbeat: {e}")
#     exit(1)  # Exit the script if connection fails

# # Continuously listen for messages
# while True:
#     try:
#         msg = master.recv_match(blocking=True)
#         if msg:
#             # Print the received message
#             msg_type = msg.get_type()
#             if msg_type == 'HEARTBEAT':
#                 print(f"Heartbeat received: {msg}")
#             elif msg_type == 'GPS_RAW_INT':
#                 print(f"GPS Data: Latitude={msg.lat}, Longitude={msg.lon}, Altitude={msg.alt}")
#             elif msg_type == 'BATTERY_STATUS':
#                 print(f"Battery Status: Voltage={msg.voltages[0]}V")
#             else:
#                 print(f"Received {msg_type} message: {msg}")
#         else:
#             print("No message received.")
#     except Exception as e:
#         print(f"Error in receiving or processing message: {e}")
#         time.sleep(1)  # Sleep for a second before retrying to avoid busy waiting


import subprocess
from pymavlink import mavutil

# Connect to the MAVLink connection (listening for incoming UDP packets)
RPI_IP = "0.0.0.0"  # Raspberry Pi will listen on all interfaces
RPI_PORT = 14550    # Default MAVLink port
connection = mavutil.mavlink_connection(f'udpin:{RPI_IP}:{RPI_PORT}')

# Print connected message
print(f"Connected to publisher via MAVLink on {RPI_IP}:{RPI_PORT}")

# Function to handle Orbit Mode
def handle_orbit_mode():
    print("Orbit mode command received. Executing orbitmode.py...")
    try:
        # Run the orbitmode.py file
        subprocess.run(["python3", "orbitmode.py"], check=True)
    except subprocess.CalledProcessError as e:
        print(f"Error executing orbitmode.py: {e}")
    except FileNotFoundError:
        print("orbitmode.py not found. Make sure the file is in the same directory.")

# Wait for messages
while True:
    msg = connection.recv_match(blocking=True)
    if msg:
        print(f"Received message: {msg}")
        
        # Handling different commands received
        if msg.get_type() == 'COMMAND_LONG':
            # Checking if it's a Takeoff command
            if msg.command == mavutil.mavlink.MAV_CMD_NAV_TAKEOFF:
                altitude = msg.param7  # Altitude from the command parameters
                print(f"Takeoff command received. Altitude: {altitude}m")
                # Implement drone takeoff logic here

            # Checking if it's a Land command
            elif msg.command == mavutil.mavlink.MAV_CMD_NAV_LAND:
                print("Land command received.")
                # Implement drone landing logic here

            # Checking if it's an Arm command
            elif msg.command == mavutil.mavlink.MAV_CMD_COMPONENT_ARM_DISARM and msg.param1 == 1:
                print("Arm command received.")
                # Implement drone arming logic here

            # Checking if it's a Disarm command
            elif msg.command == mavutil.mavlink.MAV_CMD_COMPONENT_ARM_DISARM and msg.param1 == 0:
                print("Disarm command received.")
                # Implement drone disarming logic here

            # Checking if it's an Orbit Mode command (custom command)
            elif msg.command == 3000 :  # Replace with the appropriate command ID for Orbit Mode
                handle_orbit_mode()

        # Add other command handling as needed
