
import socket

HOST = "192.168.0.104"  
PORT = 7809

client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

client.connect((HOST, PORT))
print("Connected to server.")

while True:
        msg = input("Client: ")
        client.send(msg.encode())

        if msg.lower() == "bye":
                break

        server_msg = client.recv(1024).decode()
        print("Server:", server_msg)

client.close()