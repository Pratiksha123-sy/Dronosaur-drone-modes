import asyncio
import websockets

async def drone_command_handler(websocket, path):
    async for command in websocket:
        print(f"Received Command: {command}")
        
        # Handle commands (Example: Takeoff)
        if command == "TAKEOFF":
            response = "Drone Taking Off!"
            # Yahan MAVLink ka takeoff command likhna hoga
        else:
            response = "Unknown Command"
        
        await websocket.send(response)

start_server = websockets.serve(drone_command_handler, "0.0.0.0", 8765)

asyncio.get_event_loop().run_until_complete(start_server)
asyncio.get_event_loop().run_forever()