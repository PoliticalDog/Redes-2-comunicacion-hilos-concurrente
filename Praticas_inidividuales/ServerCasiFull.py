import socket
import numpy as np
import threading
from queue import Queue

HOST = "172.100.84.81"
PORT = 65432
#MAX_JUGADORES = 2
buffer_size = 1024

# Control del acceso compartido al tablero
tablero_lock = threading.Lock()

class ConnectionPool:
    def __init__(self, max_size):
        self.pool = Queue(max_size)
        self.max_size = max_size

    def add_connection(self, conn):
        if self.pool.qsize() < self.max_size:
            self.pool.put(conn)
            print("Conexión agregada al pool")
            return True
        else:
            print("Error, el pool de conexiones está lleno")
            return False

    def get_connection(self):
        if not self.pool.empty():
            conn = self.pool.get()
            print("Conexión asignada desde el pool")
            return conn
        else:
            print("No hay conexiones disponibles en el pool")
            return None

    def release_connection(self, conn):
        self.add_connection(conn)

class GameHandler:
    def __init__(self, filas, columnas):
        self.filas = filas
        self.columnas = columnas
        self.tablero = np.full((self.filas, self.columnas), " ")
        self.simbolos = ["X", "O", "A", "B", "C", "D", "E", "G"]
        self.jugadores = []
        self.turno_actual = 0
        self.juego_activo = True

    def agregar_jugador(self, conn, addr):
        simbolo = self.simbolos[len(self.jugadores)]
        self.jugadores.append((conn, addr, simbolo))
        conn.sendall(f"Tu símbolo es {simbolo}".encode())
        conn.sendall(str(filas).encode())

    def verificar_ganador(self, simbolo):
        with tablero_lock:
            for i in range(self.filas):
                if all(self.tablero[i, j] == simbolo for j in range(self.columnas)) or all(self.tablero[j, i] == simbolo for j in range(self.filas)):
                    return True
            if all(self.tablero[i, i] == simbolo for i in range(self.filas)):
                return True
            if all(self.tablero[i, self.columnas - 1 - i] == simbolo for i in range(self.filas)):
                return True
        return False

    def verificar_empate(self):
        with tablero_lock:
            return all(self.tablero[i, j] != " " for i in range(self.filas) for j in range(self.columnas))

    def enviar_jugada(self, fila, columna, simbolo):
        with tablero_lock:
            columna_letra = chr(columna + ord('A'))
            fila_numero = fila + 1
            mensaje = f"JUGADA {columna_letra} {fila_numero} {simbolo}"
            for conn, _, _ in self.jugadores:
                conn.sendall(mensaje.encode())

    def remover_jugador(self, conn):
        with tablero_lock:
            self.jugadores = [(c, addr, sym) for c, addr, sym in self.jugadores if c != conn]
        print(f"Jugador desconectado. Hilos activos: {threading.active_count() - 1}")
        if not self.jugadores:
            self.juego_activo = False

    def terminar_juego(self):
        self.juego_activo = False
        for c, _, _ in self.jugadores:
            try:
                c.sendall("El juego ha terminado.".encode())
            except:
                pass

class ClienteHandler(threading.Thread):
    def __init__(self, conn, addr, game_handler):
        super().__init__()
        self.conn = conn
        self.addr = addr
        self.game_handler = game_handler
        self.simbolo = None

    def run(self):
        try:
            self.simbolo = self.game_handler.simbolos[len(self.game_handler.jugadores)]
            self.game_handler.agregar_jugador(self.conn, self.addr)

            if len(self.game_handler.jugadores) == MAX_JUGADORES:
                print("Juego iniciado con todos los jugadores")
                primer_jugador_conn, _, _ = self.game_handler.jugadores[0]
                primer_jugador_conn.sendall("Tu turno".encode())

            while self.game_handler.juego_activo:
                if self.game_handler.jugadores[self.game_handler.turno_actual][0] == self.conn:
                    try:
                        jugada = self.conn.recv(buffer_size).decode().strip()
                        if not jugada:
                            raise ConnectionResetError

                        try:
                            columna = ord(jugada[0].upper()) - ord('A')
                            fila = int(jugada[1]) - 1
                            if not (0 <= fila < self.game_handler.filas and 0 <= columna < self.game_handler.columnas):
                                self.conn.sendall("Jugada fuera de rango. Intenta de nuevo.".encode())
                                continue
                            with tablero_lock:
                                if self.game_handler.tablero[fila, columna] != " ":
                                    self.conn.sendall("Posición ya ocupada. Intenta de nuevo.".encode())
                                    continue
                                self.game_handler.tablero[fila, columna] = self.simbolo
                            self.game_handler.enviar_jugada(fila, columna, self.simbolo)

                            if self.game_handler.verificar_ganador(self.simbolo):
                                self.conn.sendall("GANASTE".encode())
                                for c, _, _ in self.game_handler.jugadores:
                                    if c != self.conn:
                                        c.sendall("PERDISTE".encode())
                                self.game_handler.terminar_juego()
                                break

                            if self.game_handler.verificar_empate():
                                for c, _, _ in self.game_handler.jugadores:
                                    c.sendall("EMPATE".encode())
                                self.game_handler.terminar_juego()
                                break

                            self.game_handler.turno_actual = (self.game_handler.turno_actual + 1) % MAX_JUGADORES
                            siguiente_jugador_conn, _, _ = self.game_handler.jugadores[self.game_handler.turno_actual]
                            siguiente_jugador_conn.sendall("Tu turno".encode())

                        except (ValueError, IndexError):
                            self.conn.sendall("Formato de jugada inválido. Intenta de nuevo.".encode())
                            continue

                    except (ConnectionResetError, ConnectionAbortedError):
                        print(f"Jugador {self.addr} se ha desconectado.")
                        self.game_handler.remover_jugador(self.conn)
                        break

        finally:
            self.conn.close()
            print(f"Conexión cerrada con {self.addr}. Hilos activos: {threading.active_count() - 1}")

class Server:
    def __init__(self, host, port, filas, columnas):
        self.host = host
        self.port = port
        self.game_handler = GameHandler(filas, columnas)

    def start(self):
        with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as TCPServerSocket:
            TCPServerSocket.bind((self.host, self.port))
            TCPServerSocket.listen()
            players = 0
            print("Servidor TCP en espera de conexiones")

            while True:
                if threading.active_count() == (MAX_JUGADORES + 1) and players == MAX_JUGADORES:
                    break
                conn, addr = TCPServerSocket.accept()
                if len(self.game_handler.jugadores) < MAX_JUGADORES:
                    cliente_handler = ClienteHandler(conn, addr, self.game_handler)
                    cliente_handler.start()
                    print(f"Cliente conectado desde {addr}. Hilos activos: {threading.active_count()}")
                    players = players + 1
                else:
                    print("Conexión rechazada: el juego ya tiene el número máximo de jugadores")
                    conn.close()

while True:
    print("¿Cuántos jugadores se van a unir? (Minimo 2, Máximo 8)")
    MAX_JUGADORES = int(input())
    if MAX_JUGADORES > 1 and MAX_JUGADORES < 9:
        break
    else:
        print("Numero de jugadores erroneo")
        
while True:
    print("¿Qué tablero se va a usar? (Principiante 1, Avanzado 2)")
    tablero = int(input())
    if tablero > 0 and tablero < 3:
        break
    else:
        print("No existe ese teclado, prueba con: 1 o 2")
        
if tablero == 1:
    filas = 3
    columnas = 3
else:
    filas = 5
    columnas = 5

if __name__ == "__main__":
    server = Server(HOST, PORT, filas, columnas)
    server.start()