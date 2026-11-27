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

# TODO 4: Wait for a client connection
connection, address = server.accept()

# TODO 5: Print the client's address
print("Client connected:", address)

data = connection.recv(1024)
decode_data = data.decode("utf-8")
print("Received: ", decode_data)

# TODO 6: Close the client and server sockets
connection.close()
server.close()
