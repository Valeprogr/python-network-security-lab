
import socket

host = "127.0.0.1"
port = 8000

message = "Hello from the client!"

# TODO 1: Connect to the TCP server
tcp_server = socket.create_connection((host, port))

# TODO 2: Convert the message into bytes
encoded_message = message.encode("utf-8")

# TODO 3: Send the message with sendall()
tcp_server.sendall(encoded_message)

# TODO 4: Close the connection
tcp_server.close()
