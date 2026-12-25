import socket
HOST="192.168.56.1"
PORT=7809
client=socket.socket(socket.AF_INET,socket.SOCK_STREAM)
client.connect((HOST,PORT))
print("Connected to server")
while True:
    client_msg=input("Client:")
    client.send(client_msg.encode())
    if client_msg=="bye":
        print("Client disconnected")
        break
    server_msg=client.recv(1024).decode()
    print("Server:",server_msg)

client.close()    
