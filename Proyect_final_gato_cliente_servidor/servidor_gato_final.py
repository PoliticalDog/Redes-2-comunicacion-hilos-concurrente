import socket
import numpy as np  # Librería para usar arreglos
import random  # Librería para usar valores aleatorios
import time  # Librería para medir el tiempo de conexión

HOST = "192.168.1.129"  # Dirección del servidor (cambiar a la IP de la máquina servidor)
PORT = 65432  # Puerto del servidor
buffer_size = 1024

filas = 0
columnas = 0
jugador = "x"  # Símbolo del jugador
servidor = "o"  # Símbolo del servidor

# Función para establecer la dificultad
def dificultad():
    global filas, columnas
    if dif == "1":
        filas, columnas = 3, 3
    else:
        filas, columnas = 5, 5
    return filas, columnas

# Inicializar el tablero del servidor
def inicializar_tablero():
    return np.full((filas, columnas), " ")

# Función para verificar si hay un ganador
def verificar_ganador(tablero, simbolo):
    # Verificando por filas, columnas y diagonales
    for i in range(filas):
        if all(tablero[i, j] == simbolo for j in range(columnas)) or all(tablero[j, i] == simbolo for j in range(filas)):
            return True
    if all(tablero[i, i] == simbolo for i in range(min(filas, columnas))):
        return True
    if all(tablero[i, columnas - 1 - i] == simbolo for i in range(min(filas, columnas))):
        return True
    return False

# Función para verificar si hay un empate
def verificar_empate(tablero):
    return all(tablero[i, j] != " " for i in range(filas) for j in range(columnas))

# Función para manejar la jugada del servidor (aleatoria)
def jugada_server():
    while True:
        rnd1 = random.randint(0, filas - 1)
        rnd2 = random.randint(0, columnas - 1)
        if tablero_server[rnd1, rnd2] == " ":
            tablero_server[rnd1, rnd2] = servidor
            return f"{chr(ord('A') + rnd2)}{rnd1 + 1}"

# Inicializar el servidor TCP
with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as TCPServerSocket:
    TCPServerSocket.bind((HOST, PORT))
    TCPServerSocket.listen()
    print("El servidor TCP está disponible y en espera de solicitudes")

    Client_conn, Client_addr = TCPServerSocket.accept()
    with Client_conn:
        print("Conectado a", Client_addr)

        # Iniciar el temporizador
        start_time = time.time()

        # Recibir la dificultad del cliente
        dif = Client_conn.recv(buffer_size).decode()
        filas, columnas = dificultad()
        tablero_server = inicializar_tablero()

        limpiar = False
        while not limpiar:
            # Recibir la jugada del cliente
            data = Client_conn.recv(buffer_size).decode()
            if not data:
                break
            print(f"Jugada del cliente: {data}")

            # Actualizar el tablero del servidor con la jugada del cliente
            fila, columna = int(data[1]) - 1, ord(data[0].upper()) - ord('A')
            if tablero_server[fila, columna] != " ":
                print("Jugada incorrecta por parte del cliente")
                Client_conn.sendall("Posición ya ocupada, intenta de nuevo".encode())
                continue

            #Actualización del tablero del servidor con jugada del cliente
            tablero_server[fila, columna] = jugador

            # Verificar si el cliente ha ganado
            if verificar_ganador(tablero_server, jugador):
                Client_conn.sendall("1".encode())  # Cliente ganó
                print("El cliente gano.")
                break

            # Verificar si hay empate
            if verificar_empate(tablero_server):
                Client_conn.sendall("3".encode())  # Empate
                print("El juego terminó en empate.")
                break

            # Realizar la jugada del servidor
            jugada_servidor = jugada_server()
            print(f"Jugada del servidor: {jugada_servidor}")

            # Enviar la jugada del servidor al cliente y continuar
            Client_conn.sendall(f"0,{jugada_servidor}".encode())  # Juego continúa, se envía la jugada del servidor

            # Verificar si el servidor ha ganado
            if verificar_ganador(tablero_server, servidor):
                Client_conn.sendall("2".encode())  # Cliente perdió
                print("El servidor gano.")
                break

            # Verificar si hay empate después de la jugada del servidor
            if verificar_empate(tablero_server):
                Client_conn.sendall("3".encode())  # Empate
                print("El juego terminó en empate.")
                break

        # Finalizar el temporizador
        end_time = time.time()
        elapsed_time = end_time - start_time
        print(f"El cliente estuvo conectado durante {elapsed_time:.2f} segundos.")