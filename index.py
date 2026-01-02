import socket

# Create UDP socket Ipv4
server_socket = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
# Bind to socket {IP, PORT}
server_socket.bind(("127.0.0.1", 5000))
# Receive and print data
while True:
    data, address = server_socket.recvfrom(1024)
    print(f"Reveived message: {data.decode()} from {address}")