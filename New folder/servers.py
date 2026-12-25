import socket
HOST="192.168.56.1"
PORT=7809
server=socket.socket(socket.AF_INET,socket.SOCK_STREAM)
server.bind((HOST,PORT))
server.listen(3)
connection,address=server.accept()
print("Connected to:",address)
while True:
        client_msg=connection.recv(1024).decode()
        print("client:",client_msg)
        if(client_msg.lower()=="bye"):
                print("Disconnecteed")
                break
        server_msg=input("Server:")
        connection.send(server_msg.encode())
        if(server_msg.lower()=="bye"):
                print("Disconnecteed")
                break
connection.send(b"Thank you ")
connection.close()
server.close()