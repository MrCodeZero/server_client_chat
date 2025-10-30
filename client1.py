import socket

def client_side():
    host = socket.gethostname()
    port = 8080

    client_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    client_socket.connect((host, port))

    message = input("Type here : -> ")

    while message.lower().strip():
        client_socket.send(message.encode())
        data = client_socket.recv(1024).decode()

        print("Response : " + data)

        message = input("You: -> ")
    
    client_socket.close()

if __name__ == '__main__':
    client_side()