import socket

host = "127.0.0.1"
port = 12345

# Create UDP socket
client = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)

msg = input("Enter message: ")

# Send message to server
client.sendto(msg.encode(), (host, port))

# Receive reply from server
response, _ = client.recvfrom(1024)
print("Server reply:", response.decode())

# Close socket
client.close()