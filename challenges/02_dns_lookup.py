import socket

domain = input("Enter Website:")


try:
    # TODO: Resolve the domain to an IP address
    domain_ip_address =  socket.gethostbyname(domain)
    # TODO: Print the result
    print("Domain ip address :",domain_ip_address )
except socket.gaierror:
    print("Error: Domain could not be resolved!")
