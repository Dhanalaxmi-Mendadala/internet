# client.py
import socket
import threading

HOST = '192.168.39.10'  # server LAN IP
PORT = 5000

client_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
client_socket.connect((HOST, PORT))
print(f"Connected to server {HOST}:{PORT}")

def receive_messages():
    while True:
        try:
            data = client_socket.recv(1024)
            if not data:
                print("Connection closed by server.")
                break
            print(f"Server: {data.decode()}")
        except:
            break

def send_messages():
    while True:
        message = input()
        if message.lower() == 'exit':
            client_socket.close()
            break
        client_socket.send(message.encode())

# Start threads
threading.Thread(target=receive_messages, daemon=True).start()
threading.Thread(target=send_messages, daemon=True).start()

# Keep main thread alive
while True:
    pass
