import socket

server_name = "127.0.0.1"
server_port = 12530

server_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
server_socket.bind((server_name, server_port))
server_socket.listen(1)

print("The server is ready to receive")

try:
    connection_socket, address = server_socket.accept()

    try:
        filename = connection_socket.recv(1024).decode().strip()

        try:
            with open(filename, "r", encoding="utf-8") as file:
                file_contents = file.read()

            connection_socket.sendall(file_contents.encode("utf-8"))
            print("File contents sent successfully")

        except FileNotFoundError:
            connection_socket.sendall(b"File not found")

    finally:
        connection_socket.close()

finally:
    server_socket.close()
    print("Server connection closed")