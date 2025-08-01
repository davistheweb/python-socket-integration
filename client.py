import socket

client_socket = socket.socket()
client_socket.connect(("localhost", 8080))

while True:
    msg = input("You: ")
    client_socket.send(msg.encode())
    res =  client_socket.recv(1024).decode()
    print("Server Response:", res)