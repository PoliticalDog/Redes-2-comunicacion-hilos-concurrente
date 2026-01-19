import socket
import numpy as np  # Librería para usar arreglos

filas, columnas = 3, 3  # Tablero fijo de 3x3
jugador = "x"  # Símbolo del jugador
oponente = "o"  # Símbolo del oponente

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

# Función para verificar si hay un ganador
def verificar_ganador(tablero, simbolo):
    for i in range(filas):
        if all(tablero[i, j] == simbolo for j in range(columnas)) or all(tablero[j, i] == simbolo for j in range(filas)):
            return True
    if all(tablero[i, i] == simbolo for i in range(filas)):
        return True
    if all(tablero[i, columnas - 1 - i] == simbolo for i in range(filas)):
        return True
    return False

# Función para verificar si hay un empate
def verificar_empate(tablero):
    return all(tablero[i, j] != " " for i in range(filas) for j in range(columnas))

HOST = input("A qué dirección te quieres conectar:\n")
PORT = int(input("A qué puerto te quieres conectar:\n"))

try:
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as TCPClientSocket:
        TCPClientSocket.connect((HOST, PORT))
        print("Conectado al servidor. Esperando oponente...")

        # Inicializar el tablero del cliente
        tablero_cliente = inicializar_tablero()
        Error = 0 #Variable para control de errores y que no se cicle el programa

        while True:
            # Recibir el turno del servidor si es que no hubo error en la primer escritura dle cliente
            if Error == 0:
                turno = TCPClientSocket.recv(1024).decode()

            if turno == "Tu turno":
                imprimir_tablero(tablero_cliente)
                jugada = input(f"Introduce tu jugada (ej. A1, B2, ... hasta C3): ").upper()

                # Validar la jugada
                if len(jugada) < 2 or jugada[0] not in "ABC"[:columnas] or not jugada[1].isdigit() or int(jugada[1]) not in range(1, filas + 1):
                    print("Jugada inválida. Debes introducir una coordenada válida, como A1, B2 o C3.")
                    Error = Error + 1 
                    turno = "Tu turno"
                    continue

                # Verificar si la jugada es válida en el tablero del cliente
                fila, columna = int(jugada[1]) - 1, ord(jugada[0]) - ord('A')
                if tablero_cliente[fila, columna] != " ":
                    print("Posición ya ocupada. Intenta de nuevo.")
                    Error = Error + 1
                    turno = "Tu turno"
                    continue

                # Registrar la jugada del jugador en el tablero del cliente
                tablero_cliente[fila, columna] = jugador

                # Verificar si el jugador ha ganado
                if verificar_ganador(tablero_cliente, jugador):
                    imprimir_tablero(tablero_cliente)
                    print("¡Felicidades! Ganaste.")
                    TCPClientSocket.sendall("GANASTE".encode())
                    break

                # Verificar si hay empate
                if verificar_empate(tablero_cliente):
                    imprimir_tablero(tablero_cliente)
                    print("El juego terminó en empate.")
                    TCPClientSocket.sendall("EMPATE".encode())
                    break

                # Enviar la jugada al servidor
                TCPClientSocket.sendall(jugada.encode())
                Error = 0

            # Recibir la jugada del oponente
            else:
                if turno == "GANASTE":
                    imprimir_tablero(tablero_cliente)
                    print("¡Felicidades! Ganaste.")
                    break
                elif turno == "PERDISTE":
                    imprimir_tablero(tablero_cliente)
                    print("Lástima, el oponente ganó.")
                    break
                elif turno == "EMPATE":
                    imprimir_tablero(tablero_cliente)
                    print("El juego terminó en empate.")
                    break
                elif turno == "Posición ya ocupada, intenta de nuevo":
                    print("El servidor indica que la posición ya está ocupada. Intenta de nuevo.")
                    continue

                print(f"Jugada del oponente: {turno}")

                # Actualizar el tablero con la jugada del oponente
                fila, columna = int(turno[1]) - 1, ord(turno[0]) - ord('A')
                tablero_cliente[fila, columna] = oponente

                # Verificar si el oponente ha ganado
                if verificar_ganador(tablero_cliente, oponente):
                    imprimir_tablero(tablero_cliente)
                    print("Lástima, el oponente ganó.")
                    break

except ConnectionRefusedError:
    print("No se pudo conectar al servidor. Verifica la dirección IP y el puerto.")
except ConnectionResetError:
    print("La conexión con el servidor se ha cerrado inesperadamente.")
except Exception as e:
    print(f"Ocurrió un error inesperado: {e}")