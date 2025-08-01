import socket

server_socket = socket.socket()
server_socket.bind(('localhost', 8080))
server_socket.listen(1)

print("Server is listening on Local: http://localhost:8090 port: 8080")

conn, addr = server_socket.accept()
print(f"Connected with {addr}")

while True:
    data = conn.recv(1024).decode()
    if not data:
        break
    print(f"Client: {data}")
    conn.send(f"Recieved: {data}".encode())


conn.close()