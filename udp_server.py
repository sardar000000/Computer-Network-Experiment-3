import socket


# Create a UDP socket (IPv4, datagram).
server_socket = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)

# Bind to the loopback address and port from Experiment 3.
server_address = ("127.0.0.1", 12345)
server_socket.bind(server_address)

print("UDP Server is running...", flush=True)
print("Waiting for client messages...", flush=True)

try:
    while True:
        # Receive a datagram and the sender's address.
        message, client_address = server_socket.recvfrom(1024)
        print("Client:", message.decode(), flush=True)
        print("Client Address:", client_address, flush=True)

        # Send an acknowledgment to that client.
        response = "Message received by UDP Server"
        server_socket.sendto(response.encode(), client_address)
except KeyboardInterrupt:
    pass
finally:
    server_socket.close()
