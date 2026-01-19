#!/usr/bin/env python3

import socket
import sys
import threading

#Clase que va almacenando las conexiones
class ConnectionPool:
    #Inicializa el pool de conexiones.
    def __init__(self, max_conexiones):
        self.max_conexiones = max_conexiones
        self.listaconexiones = []
        self.lock = threading.Lock()  # Usamos un lock para asegurar que las operaciones en la lista sean seguras
        print("Estado: Starting")

    #Agrega una conexión al pool, si hay espacio disponible.
    def agregar_conexion(self, conn):
        with self.lock:
            if len(self.listaconexiones) < self.max_conexiones:
                self.listaconexiones.append(conn)
                print(f"Conexión agregada: {conn.getpeername()} (Numero de conexiones: {len(self.listaconexiones)})")
            else:
                print("El número máximo de conexiones ha sido alcanzado.")
                conn.close()

    #Elimina una conexión del pool.
    def eliminar_conexion(self, conn):
        print("Estado: Stopping")
        with self.lock:
            if conn in self.listaconexiones:
                self.listaconexiones.remove(conn)
                print(f"Conexión eliminada: {conn.getpeername()} (Conexiones restantes: {len(self.listaconexiones)})")

    #Revisa y gestiona el estado de las conexiones.
    def gestionar_conexiones(self):
        with self.lock:
            for conn in self.listaconexiones:
                if conn.fileno() == -1:
                    self.listaconexiones.remove(conn)
            print("Hilos activos:", threading.active_count())
            print("Enumeración de hilos:", threading.enumerate())
            print("Conexiones activas:", len(self.listaconexiones))
            print("Lista de conexiones:", self.listaconexiones)

    def msg_masivo(self, message):
        with self.lock:
            for conn, addr in self.connections:
                try:
                    conn.sendall(message.encode('utf-8'))
                    print(f"Mensaje enviado a {addr}: {message}")
                except Exception as e:
                    print(f"Error al enviar mensaje a {addr}: {e}")


def servirPorSiempre(socketTcp, pool):
    try:
        while True:
            print("Estado: Running")
            client_conn, client_addr = socketTcp.accept()
            print("\n\nConectado a", client_addr)

            pool.agregar_conexion(client_conn)  # Agregar la conexión al pool

            thread_read = threading.Thread(target=recibir_datos, args=[client_conn, client_addr, pool])
            thread_read.start()

            pool.gestionar_conexiones()  # Gestionar las conexiones activas
    except Exception as e:
        print(e)

def recibir_datos(conn, addr, pool):
    try:
        cur_thread = threading.current_thread()
        print(f"Recibiendo datos del cliente {addr} en el hilo {cur_thread.name}")
        while True:
            data = conn.recv(1024)
            if not data:
                print("Fin de transferencia de datos del cliente:", addr)
                break
            print("Mensaje del cliente:", data)
            response = bytes("{}: {}".format(cur_thread.name, data.decode('ascii')), 'ascii')
            conn.sendall(response)
    except Exception as e:
        print("Estado: Error")
        print(e)
    finally:
        # Cerrar la conexión y eliminarla del pool
        pool.eliminar_conexion(conn)
        conn.close()       
        print("Estado: Stopped")
        pool.msg_masivo("Se ha ido un cliente")
        print("Conexión cerrada con el cliente:", addr)

# Configuración del servidor
serveraddr = ("172.100.93.184", 65432)
max_conexiones = 5  # Define el tamaño máximo del pool de conexiones

# Crear el pool de conexiones
pool = ConnectionPool(max_conexiones)

# Configurar el servidor TCP
with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as TCPServerSocket:
    TCPServerSocket.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
    TCPServerSocket.bind(serveraddr)
    TCPServerSocket.listen(max_conexiones)
    print("El servidor TCP está disponible y en espera de solicitudes")

    # Iniciar el servidor para aceptar conexiones
    servirPorSiempre(TCPServerSocket, pool)