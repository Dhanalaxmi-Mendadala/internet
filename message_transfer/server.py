# server.py
import socket
import threading

HOST = '192.168.39.10'  # replace with your server LAN IP
PORT = 5000

# Create TCP socket
server_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
server_socket.bind((HOST, PORT))
server_socket.listen(1)
print(f"Server listening on {HOST}:{PORT}...")

conn, addr = server_socket.accept()
print(f"Connected to {addr}")

def receive_messages():
    while True:
        try:
            data = conn.recv(1024)
            if not data:
                print("Connection closed by client.")
                break
            print(f"Client: {data.decode()}")
        except:
            break

def send_messages():
    while True:
        message = input()
        if message.lower() == 'exit':
            conn.close()
            break
        conn.send(message.encode())

# Start threads
threading.Thread(target=receive_messages, daemon=True).start()
threading.Thread(target=send_messages, daemon=True).start()

# Keep the main thread alive
while True:
    pass
