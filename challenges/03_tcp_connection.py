# Sviluppare un piccolo programma Python che verifichi
# se è possibile stabilire una connessione TCP
# verso un server sulla porta 443.

import socket

domain = input("Enter domain: ")
# La porta 443 e' la porta TCP standard utilizzata da HTTPS
#port = 443

port = input("Enter a PORT: ")
try:
    # TODO 1: Resolve the domain to an IP address
    ip_address = socket.gethostbyname(domain)
    # TODO 2: Print the IP address
    print("IP address: ", ip_address)
    # TODO 3: Establish a TCP connection
    # Hint: socket.create_connection(...)
    connection = socket.create_connection((ip_address, port), timeout=3)
    # TODO 4: Print a success message
    print(f"TCP connection to port {port} successful!")
    # TODO 5 : close connection
    connection.close()
except OSError:
    print("Connection failed!")
