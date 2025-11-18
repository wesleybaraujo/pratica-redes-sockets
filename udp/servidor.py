import socket

s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM) #AF_INET se refere ao IPv4 e SOCK_STREAM ao TCP (UDP é SOCK_DGRAM)

server_address = ('', 5000) #string vazia permite que o servidor receba conexão de qualquer endereço IP que a máquina possua

s.bind(server_address)

while True:
   data, addr = s.recvfrom(1024) # tamanho do buuffer é 1024 bytes
   print("Mensagem recebida: %s" % data)