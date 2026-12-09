'''import socket
def start_server():
    server_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    host = '127.0.0.1'
    port = 12345

    server_socket.bind((host, port))
    server_socket.listen(5)
    print("sever is listening  ")
    while True:
        client_socket, addr = server_socket.accept()
        print(f"got a connection from {addr}")
        data = client_socket.recv(1024).decode('utf-8')
        print(f"received data: {data}")
        response ="thank you for connecting"
        client_socket.send(response.encode('utf-8'))
        client_socket.close()
    Start_server()'''




'''import socket
import threading

def start_server():
    server_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

    host = '127.0.0.1'
    port = 12345

    server_socket.bind((host, port))
    server_socket.listen(5)

    print("Server is listening...")

    client_socket, addr = server_socket.accept()

    print(f"Got a connection from {addr}")

    data = client_socket.recv(1024).decode('utf-8')
    print(f"Received data: {data}")

    response = "Thank you for connecting"

    client_socket.send(response.encode('utf-8'))

    client_socket.close()
    server_socket.close()


def start_client():
    client_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

    host = '127.0.0.1'
    port = 12345

    client_socket.connect((host, port))

    message = "Hello Server"

    client_socket.send(message.encode('utf-8'))

    response = client_socket.recv(1024).decode('utf-8')

    print("Server response:", response)

    client_socket.close()


server_thread = threading.Thread(target=start_server)
server_thread.start()

start_client()

server_thread.join()'''


import re 
pattern = r"hello"
text = "hello world"
match = re.search(pattern, text)
match = re.search(pattern, text)
print(f"Found: {bool(match)}")