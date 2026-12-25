import socket

HOST = "192.168.0.104"
PORT = 7809

server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
server.bind((HOST, PORT))
server.listen(3)

print("Waiting for client connection...")

connection, address = server.accept()
print("Connected to:", address)

while True:
        client_msg = connection.recv(1024).decode()

        print("Client:", client_msg)

        if client_msg.lower() == "bye":
                print("Client disconnected.")
                break

        server_msg = input("Server: ")
        connection.send(server_msg.encode())

        if server_msg.lower() == "bye":
                print("Server closing connection.")
                break

connection.send(b"Thank you for connecting!")
connection.close()
server.close()
