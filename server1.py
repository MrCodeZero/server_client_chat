import socket

def server_side():
    host = socket.gethostname()
    port = 8080

    server_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    server_socket.bind((host, port))

    server_socket.listen(7)
    conn,  address = server_socket.accept()
    print("Incoming Connection: " + str(address))
    while True:
        data = conn.recv(1024).decode()
        if not data:
            break
        print("conneted user : " + str(data))
        data = input("Server ->")
        conn.send(data.encode())
    server_socket.close()

if __name__ == '__main__':
    server_side()