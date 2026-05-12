import socket

# Server settings
HOST = '0.0.0.0'  # Accept connections from any IP
PORT = 12345      # Port to listen on

# Create a socket
server_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
server_socket.bind((HOST, PORT))
server_socket.listen(1)
print(f"Server listening on {HOST}:{PORT}")

while True:
    conn, addr = server_socket.accept()
    print(f"Connected by {addr}")
    data = conn.recv(1024).decode()  # Receive data
    if not data:
        break
    print(f"Received command: {data}")

    # Simulate processing the "birds-eye mode"
    if data == "birds_eye_mode":
        print("Activating bird's-eye mode...")
        conn.sendall("Bird's-eye mode activated!".encode())  # Send response

    conn.close()