import socket

server_port = 12000
server_socket = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
server_socket.bind(("127.0.0.1", server_port))

print("The server is ready to receive")

try:
    while True:
        data, client_address = server_socket.recvfrom(2048)
        filename = data.decode("utf-8").strip()

        try:
            with open(filename, "r", encoding="utf-8") as file:
                file_contents = file.read(2048)

            server_socket.sendto(file_contents.encode("utf-8"), client_address)

        except FileNotFoundError:
            server_socket.sendto(b"File not found", client_address)

except KeyboardInterrupt:
    print("\nServer stopped")

finally:
    server_socket.close()