import socket

# Function to handle requests
def handle_request(mode):
    # Example commands for each mode
    if mode == "Takeoff":
        # Replace with your drone's takeoff command
        return "Drone taking off..."
    elif mode == "Land":
        # Replace with your drone's land command
        return "Drone landing..."
    elif mode == "Hover":
        # Replace with your drone's hover command
        return "Drone hovering..."
    elif mode == "Camera":
        # Replace with your drone's camera activation command
        return "Camera activated..."
    else:
        return "Invalid mode!"

# Server setup
host = "0.0.0.0"  # Listen on all interfaces
port = 12345

with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as server_socket:
    server_socket.bind((host, port))
    server_socket.listen(5)
    print(f"Server listening on port {port}...")

    while True:
        client_socket, addr = server_socket.accept()
        with client_socket:
            print(f"Connected by {addr}")
            data = client_socket.recv(1024).decode()
            if not data:
                break
            print(f"Received: {data}")

            # Handle the request and send a response