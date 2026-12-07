import socket

server_name = "127.0.0.1"
server_port = 12530

client_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
client_socket.connect((server_name, server_port))

try:
    filename = input("Enter file name: ")
    client_socket.sendall(filename.encode("utf-8"))
    file_contents = client_socket.recv(1024).decode("utf-8")
    print("From Server:", file_contents)
finally:
    client_socket.close()