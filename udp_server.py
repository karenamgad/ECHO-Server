import socket

server = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
server.bind(("127.0.0.1", 12345))

print("UDP Server running...")

while True:
    data, addr = server.recvfrom(1024)
    msg = data.decode()

    command = msg[0]
    text = msg[1:]

    if command == "A":
        reply = "".join(sorted(text, reverse=True))
    elif command == "C":
        reply = "".join(sorted(text))
    elif command == "D":
        reply = text.upper()
    else:
        reply = msg

    server.sendto(reply.encode(), addr)