import socket
import threading

def handle_client(conn):
    while True:
        data = conn.recv(1024)
        if not data:
            break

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

        conn.send(reply.encode())

    conn.close()


server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
server.bind(("127.0.0.1", 12345))
server.listen()

print("TCP Server running...")

while True:
    conn, addr = server.accept()
    print("Connected:", addr)

    thread = threading.Thread(target=handle_client, args=(conn,))
    thread.start()