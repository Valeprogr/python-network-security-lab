import socket
host = "127.0.0.1"
port = 8000

# TODO 1: Create a TCP socket

# AF_INET significa che utilizzi IPv4
# SOCK_STREAM significa che utilizzi un socket di tipo stream, normalmente TCP
server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

# TODO 2: Bind the socket to host and port
server.bind((host, port))

# TODO 3: Start listening for connections
server.listen()

print("Server is listening...")
