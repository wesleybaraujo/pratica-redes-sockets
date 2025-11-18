import socket

s = socket.socket(socket.AF_INET, socket.SOCK_STREAM) #AF_INET se refere ao IPv4 e SOCK_STREAM ao TCP (UDP é SOCK_DGRAM)

server_address = ('', 6000) #string vazia permite que o servidor receba conexão de qualquer endereço IP que a máquina possua

s.bind(server_address)

s.listen(1)

connection, address = s.accept()

data = connection.recv(1024)

print(data)

if not data:
   connection.sendall(data)

MSG = str(int(data.decode()) * 2)

connection.sendall(str.encode(MSG))

connection.close()
s.close()