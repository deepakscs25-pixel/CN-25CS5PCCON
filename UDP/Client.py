import socket

server_name = "127.0.0.1"
server_port = 12000

client_socket = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)

try:
    filename = input("Enter file name: ")
    client_socket.sendto(
        filename.encode("utf-8"),
        (server_name, server_port)
    )

    file_contents, server_address = client_socket.recvfrom(2048)
    print("From Server:", file_contents.decode("utf-8"))

finally:
    client_socket.close()