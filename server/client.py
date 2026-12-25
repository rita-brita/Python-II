import socket
client_socket=socket.socket(socket.AF_INET,socket.SOCK_STREAM)
host="10.107.192.107"
port=6678
client_socket.connect((host,port))
print("Connecteed to server")
while True:
    message=input("client :- ")
    client_socket.send(message.encode())
    if message.lower()=='exit':
        break
    reply=client_socket.recv(1024).decode()
    if reply.lower()=='exit':
            print("Server is disconnected")
            break
    print("Server :- ",reply)
client_socket.close()
print("The connection is closed now")