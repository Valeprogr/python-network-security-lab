import socket
import ipaddress


hostname = socket.gethostname()
print("Computer name:", hostname)



# TODO: Find the IP address
ip = socket.gethostbyname(hostname);
print ("IP info: ", ip)

# TODO: 
# Find out if your IP address is private
# IP VERSION 
# loopback
ip_object = ipaddress.ip_address(ip)

print("Is the ip address private:", ip_object.is_private)
print("IP version:", ip_object.version)
print("Is loopback", ip_object.is_loopback)

