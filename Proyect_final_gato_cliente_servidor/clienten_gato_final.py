import socket
import numpy as np  # Librería para usar arreglos

filas = 0
columnas = 0
jugador = "x"  # Símbolo del jugador
servidor = "o"  # Símbolo del servidor

#192.168.100.51
#65432

# Función para seleccionar la dificultad por parte del usuario
def dificultad():
    global filas, columnas
    if dif == "1":
        filas, columnas = 3, 3
    else:
        filas, columnas = 5, 5
    return filas, columnas

# Inicializar el tablero del cliente
def inicializar_tablero():
    return np.full((filas, columnas), " ")

# Función para imprimir el tablero
def imprimir_tablero(tablero):
    tablero_str = "  " + "  ".join(chr(ord('A') + j) for j in range(columnas)) + "\n"
    for i in range(filas):
        tablero_str += str(i + 1) + " "
        for j in range(columnas):
            if j == columnas - 1:
                tablero_str += tablero[i, j] + "\n"
            else:
                tablero_str += tablero[i, j] + " | "
        tablero_str += "-" * (4 * columnas - 1) + "\n"
    print(tablero_str)

HOST = input("A qué dirección te quieres conectar:\n")
PORT = int(input("A qué puerto te quieres conectar:\n"))

with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as TCPClientSocket:
    TCPClientSocket.connect((HOST, PORT))

    # Seleccionar dificultad
    print("Conectado al servidor.")
    print("Seleccione su dificultad...")
    dif = input("1. Principiante\n2. Avanzado\n")
    filas, columnas = dificultad()
    tablero_cliente = inicializar_tablero()
    TCPClientSocket.sendall(dif.encode())

    while True:
        
        imprimir_tablero(tablero_cliente)

        # Introducir la jugada
        jugada = input(f"Introduce tu jugada (ej. A1, B2, ... hasta {'C' if columnas == 3 else 'E'}{filas}): ").upper()

        # Validar la jugada
        if len(jugada) < 2 or jugada[0] not in "ABCDE"[:columnas] or not jugada[1].isdigit() or int(jugada[1]) not in range(1, filas + 1):
            print(f"Jugada inválida. Debes introducir una coordenada válida, como A1, B2, ... hasta {'C' if columnas == 3 else 'E'}{filas}.")
            continue

        # Verificar si la jugada es válida en el tablero del cliente
        fila, columna = int(jugada[1]) - 1, ord(jugada[0]) - ord('A')

        # Enviar la jugada al servidor
        TCPClientSocket.sendall(jugada.encode())

        # Recibir la respuesta del servidor
        data = TCPClientSocket.recv(1024).decode()

        #Notificación de jugada incorrecta al cliente
        if data == "Posición ya ocupada, intenta de nuevo":
            print("Posición ya ocupada, intenta de nuevo")
            continue

        # Registrar la jugada del jugador en el tablero del cliente
        tablero_cliente[fila, columna] = jugador

        # Procesar el estado del juego según el valor recibido del servidor
        if data == "1":
            imprimir_tablero(tablero_cliente)
            print("¡Felicidades! Ganaste.")
            break
        elif data == "2":
            imprimir_tablero(tablero_cliente)
            print("Lástima, el servidor ganó.")
            break
        elif data == "3":
            imprimir_tablero(tablero_cliente)
            print("El juego terminó en empate.")
            break
        elif data.startswith("0,"):
            # Juego continúa, actualizar el tablero con la jugada del servidor
            jugada_servidor = data.split(",")[1]
            fila, columna = int(jugada_servidor[1]) - 1, ord(jugada_servidor[0]) - ord('A')
            tablero_cliente[fila, columna] = servidor
            print(f"Jugada del servidor: {jugada_servidor}")
    # Si el bucle termina, verificar si el cliente recibió la información de ganar, perder o empate.
    if data == "2":
        print("Lástima, el servidor ganó.")
    elif data == "3":
        print("El juego terminó en empate.")
