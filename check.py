import socket
import ssl


socket.create_connection(address=("google.com", 443))
print("연결성공.")


with socket.create_connection(ssl.create_default_context()) as f:
    print(f.read())

