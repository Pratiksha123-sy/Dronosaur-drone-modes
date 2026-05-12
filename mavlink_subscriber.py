import subprocess
from pymavlink import mavutil

# Connect to the MAVLink connection (listening for incoming UDP packets)
RPI_IP = "0.0.0.0"  # Raspberry Pi will listen for all interfaces
RPI_PORT = 14550    # Default MAVLink port
connection = mavutil.mavlink_connection(f'udpin:{RPI_IP}:{RPI_PORT}')

# Print connected message
print(f"Connected to publisher via MAVLink on {RPI_IP}:{RPI_PORT}")

# Function to run external Python scripts for specific modes
def run_mode_script(script_name, *args):
    try:
        subprocess.Popen(['python3', script_name, *map(str, args)], stdout=subprocess.PIPE, stderr=subprocess.PIPE)
        print(f"Running {script_name} with arguments {args}")
    except Exception as e:
        print(f"Failed to run {script_name}: {e}")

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
                # Implement drone takeoff logic or call a script if necessary

            # Checking if it's a Land command
            elif msg.command == mavutil.mavlink.MAV_CMD_NAV_LAND:
                print("Land command received.")
                # Implement drone landing logic here

            # Checking if it's an Arm command
            elif msg.command == mavutil.mavlink.MAV_CMD_COMPONENT_ARM_DISARM and msg.param1 == 1:
                print("Arm command received.")
                # Implement drone arming logic here (e.g., enable motors)

            # Checking if it's a Disarm command
            elif msg.command == mavutil.mavlink.MAV_CMD_COMPONENT_ARM_DISARM and msg.param1 == 0:
                print("Disarm command received.")
                # Implement drone disarming logic here (e.g., disable motors)

            # Example of linking commands to specific scripts
            elif msg.command == 3000:  # Custom command ID for Orbit mode
                print("Orbit mode command received.")
                run_mode_script('orbitmode.py')

            elif msg.command == 3001:  # Custom command ID for Bird's Eye mode
                print("Bird's Eye mode command received.")
                run_mode_script('birdseyemode.py')

            elif msg.command == 3002:  # Custom command ID for Zoom Out mode
                print("Zoom Out mode command received.")
                run_mode_script('zoomoutmode.py')

            elif msg.command == 3003:  # Custom command ID for Follow Me mode
                print("Follow Me mode command received.")
                run_mode_script('followme.py')

            elif msg.command == 3004:  # Custom command ID for Dolly mode
                print("Dolly mode command received.")
                run_mode_script('dollymode.py')

            elif msg.command == 3005:  # Custom command ID for Hover mode
                print("Hover mode command received.")
                run_mode_script('hovermode.py')

            elif msg.command == 3006:  # Custom command ID for Custom mode
                print("Custom mode command received.")
                run_mode_script('custommode.py')

        # Handle any other mode-specific commands or custom logic
