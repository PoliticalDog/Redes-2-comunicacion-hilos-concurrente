import socket
import numpy as np
import threading

HOST = "192.168.1.129"
PORT = 65432
buffer_size = 1024

# Clase que maneja la lógica del juego entre dos clientes
class GameHandler(threading.Thread):
    def __init__(self, conn1, addr1, conn2, addr2):
        super().__init__()
        self.conn1 = conn1
        self.addr1 = addr1
        self.conn2 = conn2
        self.addr2 = addr2
        self.filas = 3
        self.columnas = 3
        self.tablero = np.full((self.filas, self.columnas), " ")
        self.simbolos = {"jugador1": "x", "jugador2": "o"}

    def verificar_ganador(self, simbolo):
        for i in range(self.filas):
            if all(self.tablero[i, j] == simbolo for j in range(self.columnas)) or all(self.tablero[j, i] == simbolo for j in range(self.filas)):
                return True
        if all(self.tablero[i, i] == simbolo for i in range(self.filas)):
            return True
        if all(self.tablero[i, self.columnas - 1 - i] == simbolo for i in range(self.filas)):
            return True
        return False

    def verificar_empate(self):
        return all(self.tablero[i, j] != " " for i in range(self.filas) for j in range(self.columnas))

    def run(self):
        print(f"Juego iniciado entre {self.addr1} y {self.addr2}")
        turno_actual = "jugador1"

        while True:
            # Determinar la conexión y símbolo del jugador actual
            if turno_actual == "jugador1":
                conn, simbolo = self.conn1, self.simbolos["jugador1"]
                conn_oponente = self.conn2
            else:
                conn, simbolo = self.conn2, self.simbolos["jugador2"]
                conn_oponente = self.conn1

            # Enviar mensaje para que el jugador actual realice su jugada
            conn.sendall("Tu turno".encode())
            jugada = conn.recv(buffer_size).decode()

            if jugada == "GANASTE":
                conn.sendall("GANASTE".encode())
                conn_oponente.sendall("PERDISTE".encode())
                break
            elif jugada == "EMPATE":
                conn.sendall("EMPATE".encode())
                conn_oponente.sendall("EMPATE".encode())
                break

            # Procesar la jugada recibida
            fila, columna = int(jugada[1]) - 1, ord(jugada[0]) - ord('A')
            if self.tablero[fila, columna] != " ":
                conn.sendall("Posición ya ocupada, intenta de nuevo".encode())
                continue

            self.tablero[fila, columna] = simbolo

            # Verificar si el jugador actual ha ganado
            if self.verificar_ganador(simbolo):
                conn.sendall("GANASTE".encode())
                conn_oponente.sendall("PERDISTE".encode())
                break

            # Verificar si hay empate
            if self.verificar_empate():
                conn.sendall("EMPATE".encode())
                conn_oponente.sendall("EMPATE".encode())
                break

            # Enviar la jugada al oponente y cambiar el turno
            conn_oponente.sendall(jugada.encode())
            turno_actual = "jugador2" if turno_actual == "jugador1" else "jugador1"

        # Cerrar las conexiones de ambos clientes
        self.conn1.close()
        self.conn2.close()
        print(f"Juego finalizado entre {self.addr1} y {self.addr2}")

# Clase que maneja el servidor y las conexiones de clientes
class Server:
    def __init__(self, host, port):
        self.host = host
        self.port = port
        self.clientes_espera = []

    def start(self):
        with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as TCPServerSocket:
            TCPServerSocket.bind((self.host, self.port))
            TCPServerSocket.listen()
            print("El servidor TCP está disponible y en espera de solicitudes")

            while True:
                conn, addr = TCPServerSocket.accept()
                print(f"Cliente conectado desde {addr}")
                self.clientes_espera.append((conn, addr))

                # Emparejar dos clientes para iniciar el juego
                if len(self.clientes_espera) >= 2:
                    conn1, addr1 = self.clientes_espera.pop(0)
                    conn2, addr2 = self.clientes_espera.pop(0)
                    game_handler = GameHandler(conn1, addr1, conn2, addr2)
                    game_handler.start()

# Iniciar el servidor
if __name__ == "__main__":
    server = Server(HOST, PORT)
    server.start()