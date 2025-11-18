from multiprocessing import Process
import socket
import time

def servidor():

    s = socket.socket(socket.AF_INET, socket.SOCK_STREAM) #AF_INET se refere ao IPv4 e SOCK_STREAM ao TCP (UDP é SOCK_DGRAM)

    server_address = ('', 5000) #string vazia permite que o servidor receba conexão de qualquer endereço IP que a máquina possua

    s.bind(server_address)

    s.listen(1)

    connection, address = s.accept()

    data = connection.recv(1024)

    print(data)

    if not data:
        connection.sendall(data)

    MSG = data.decode().upper()

    connection.sendall(str.encode(MSG))

    connection.close()
    s.close()


def cliente():

    time.sleep(1)

    server_address = ("127.0.0.1", 5000)

    MSG = 'Primeira mensagem em rede'

    s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

    s.connect(server_address)

    s.sendall(str.encode(MSG))

    data = s.recv(1024)

    print(f"Retorno do servidor: ${data}")

    s.close()

if __name__ == "__main__":
    processo_servidor = Process(target=servidor)
    processo_cliente = Process(target=cliente)

    processo_servidor.start()
    processo_cliente.start()

    processo_servidor.join()
    processo_cliente.join()

