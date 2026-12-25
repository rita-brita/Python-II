import socket
server_socket=socket.socket(socket.AF_INET,socket.SOCK_STREAM)
host="10.107.192.107"
port=6678
server_socket.bind((host,port))
server_socket.listen(3)
print("Waiting for the connection ......")
client_conn,add=server_socket.accept()
print("Recieved connection from ",add)
while True:
    message=client_conn.recv(1024).decode()
    if message.lower() =="exit":
        break
    print("client :- ",message)
    reply=input("server :- ")
    client_conn.send(reply.encode())
    if reply.lower()=='exit':
        break
client_conn.close()
server_socket.close()
print("The server is closed!!!!!!!!!!\n\n")