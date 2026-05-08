import socket
from datetime import datetime

HOST = "0.0.0.0"
PORT = 2222

server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
server.bind((HOST, PORT))
server.listen(5)

print(f"[+] Honeypot escuchando en puerto {PORT}")

while True:
    client, addr = server.accept()

    print(f"[{datetime.now()}] Conexión desde {addr}")

    client.send(b"SSH-2.0-OpenSSH_8.2p1 Ubuntu-4ubuntu0.5\r\n")

    data = client.recv(1024)

    print(f"[+] Datos recibidos: {data}")

    client.close()

    

