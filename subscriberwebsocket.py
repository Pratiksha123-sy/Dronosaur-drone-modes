# import asyncio
# import websockets
# import pygame
# import importlib

# # Initialize Pygame for keyboard control
# pygame.init()
# screen = pygame.display.set_mode((400, 300))

# async def execute_command(command):
#     """Execute a command based on received input."""
#     if command == "TAKEOFF":
#         print("Executing TAKEOFF...")
#     elif command == "LAND":
#         print("Executing LAND...")
#     elif command == "ORBIT_MODE":
#         print("Executing Orbit Mode...")
#         importlib.import_module("orbitmode")
#     elif command == "HOVER_MODE":
#         print("Executing Hover Mode...")
#         importlib.import_module("hovermode")
#     elif command == "DOLLY_MODE":
#         print("Executing Dolly Mode...")
#         importlib.import_module("dollymode")
#     elif command == "FOLLOW_ME_MODE":
#         print("Executing Follow Me Mode...")
#         importlib.import_module("followme")
#     elif command == "CUSTOM_MODE":
#         print("Executing Custom Mode...")
#         importlib.import_module("custommode")
#     elif command == "BIRDS_EYE_MODE":
#         print("Executing Bird's Eye Mode...")
#         importlib.import_module("birdseye")
#     else:
#         print("Unknown command received!")

# async def websocket_handler(websocket, path=None):
#     """Handles incoming WebSocket connections and messages."""
#     try:
#         async for message in websocket:
#             print(f"Received command: {message}")
#             await execute_command(message)
#             await websocket.send(f"Command '{message}' executed.")  # Send acknowledgment
#     except websockets.exceptions.ConnectionClosed:
#         print("Client disconnected")

# async def start_websocket_server():
#     """Starts the WebSocket server."""
#     server = await websockets.serve(websocket_handler, "0.0.0.0", 6000)
#     print("WebSocket server started on ws://0.0.0.0:6000")
#     await server.wait_closed()

# if __name__ == "__main__":
#     asyncio.run(start_websocket_server())

# import asyncio
# import websockets
# import pygame
# import importlib

# # Initialize Pygame for keyboard control
# pygame.init()
# screen = pygame.display.set_mode((400, 300))

# def execute_command(command):
#     """Execute a command based on received input using a switch-case approach."""
#     commands = {
#         "TAKEOFF": lambda: print("Executing TAKEOFF..."),
#         "LAND": lambda: print("Executing LAND..."),
#         "ORBIT_MODE": lambda: (print("Executing Orbit Mode..."), importlib.import_module("orbitmode")),
#         "HOVER_MODE": lambda: (print("Executing Hover Mode..."), importlib.import_module("hovermode")),
#         "DOLLY_MODE": lambda: (print("Executing Dolly Mode..."), importlib.import_module("dollymode")),
#         "FOLLOW_ME_MODE": lambda: (print("Executing Follow Me Mode..."), importlib.import_module("followme")),
#         "CUSTOM_MODE": lambda: (print("Executing Custom Mode..."), importlib.import_module("custommode")),
#         "BIRDS_EYE_MODE": lambda: (print("Executing Bird's Eye Mode..."), importlib.import_module("birdseye"))
#     }
#     commands.get(command, lambda: print("Unknown command received!"))()

# async def websocket_handler(websocket, path=None):
#     """Handles incoming WebSocket connections and messages."""
#     try:
#         async for message in websocket:
#             print(f"Received command: {message}")
#             execute_command(message)
#             await websocket.send(f"Command '{message}' executed.")  # Send acknowledgment
#     except websockets.exceptions.ConnectionClosed:
#         print("Client disconnected")

# async def start_websocket_server():
#     """Starts the WebSocket server."""
#     server = await websockets.serve(websocket_handler, "0.0.0.0", 6000)
#     print("WebSocket server started on ws://0.0.0.0:6000")
#     await server.wait_closed()

# if __name__ == "__main__":
#     asyncio.run(start_websocket_server())
import asyncio
import websockets
import pygame
import importlib

# Initialize Pygame for keyboard control
pygame.init()
screen = pygame.display.set_mode((400, 300))

# Global variable to track the currently active mode
current_mode = None

def execute_command(command):
    """Execute a command based on received input and switch modes dynamically."""
    global current_mode
    
    if current_mode == command:
        print(f"{command} is already active.")
        return
    
    print(f"Switching mode to {command}...")
    current_mode = command
    
    commands = {
        "TAKEOFF": lambda: print("Executing TAKEOFF..."),
        "LAND": lambda: print("Executing LAND..."),
        "ORBIT_MODE": lambda: (print("Executing Orbit Mode..."), importlib.import_module("orbitmode")),
        "HOVER_MODE": lambda: (print("Executing Hover Mode..."), importlib.import_module("hovermode")),
        "DOLLY_MODE": lambda: (print("Executing Dolly Mode..."), importlib.import_module("dollymode")),
        "FOLLOW_ME_MODE": lambda: (print("Executing Follow Me Mode..."), importlib.import_module("followme")),
        "CUSTOM_MODE": lambda: (print("Executing Custom Mode..."), importlib.import_module("custommode")),
        "BIRDS_EYE_MODE": lambda: (print("Executing Bird's Eye Mode..."), importlib.import_module("birdseye"))
    }
    commands.get(command, lambda: print("Unknown command received!"))()

async def websocket_handler(websocket, path=None):
    """Handles incoming WebSocket connections and messages."""
    try:
        async for message in websocket:
            print(f"Received command: {message}")
            execute_command(message)
            await websocket.send(f"Command '{message}' executed.")  # Send acknowledgment
    except websockets.exceptions.ConnectionClosed:
        print("Client disconnected")

async def start_websocket_server():
    """Starts the WebSocket server."""
    server = await websockets.serve(websocket_handler, "0.0.0.0", 6000)
    print("WebSocket server started on ws://0.0.0.0:6000")
    await server.wait_closed()

if __name__ == "__main__":
    asyncio.run(start_websocket_server())
