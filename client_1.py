import socket

client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

host = "192.168.0.106"
port = 5809

client.connect((host, port))

while True:

    print("\n1. Store Data")
    print("2. Get Data")
    print("3. Exit")

    choice = input("Enter choice: ")

    if choice == "1":

        data = input("Enter data: ")

        client.send(("STORE " + data).encode())

        reply = client.recv(1024).decode()

        print("Server:", reply)

    elif choice == "2":

        index = input("Enter index: ")

        client.send(("GET " + index).encode())

        reply = client.recv(1024).decode()

        print("Data:", reply)

    elif choice == "3":

        client.send("EXIT".encode())

        reply = client.recv(1024).decode()

        print("Server:", reply)

        break

    else:
        print("Invalid Choice")

client.close()