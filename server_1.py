import socket

server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

host = "192.168.0.106"
port = 5809

server.bind((host, port))
server.listen(1)

print("Server waiting for connection...")

client, addr = server.accept()
print("Connected with:", addr)

while True:

    command = client.recv(1024).decode()

    parts = command.split()

    if parts[0] == "STORE":

        data = " ".join(parts[1:])

        file = open("info.txt", "a")
        file.write(data + "\n")
        file.close()

        client.send("Data stored successfully".encode())

    elif parts[0] == "GET":

        index = int(parts[1])

        file = open("info.txt", "r")
        lines = file.readlines()
        file.close()

        if index < len(lines):
            client.send(lines[index].strip().encode())
        else:
            client.send("Invalid Index".encode())

    elif parts[0] == "EXIT":

        client.send("Connection Closed".encode())
        break

client.close()
server.close()