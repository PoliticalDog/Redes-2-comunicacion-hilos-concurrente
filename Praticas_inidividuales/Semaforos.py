import threading
import time

# Definimos el tamaño máximo del buffer y el buffer en sí
buffer_max_size = 10
buffer = []
lock = threading.Lock()  # Usamos un Lock para proteger el acceso al buffer
produccion = threading.Semaphore(buffer_max_size)  # Semáforo para controlar el espacio disponible en el buffer
consumo = threading.Semaphore(0)  # Semáforo para controlar el número de elementos disponibles para consumir

def productor():
    while True:
        produccion.acquire()  # Decrementa el semáforo, bloquea si el buffer está lleno
        with lock:
            # El productor agrega un ítem al buffer
            buffer.append("1")
            print("Productor: Agregó '1' al buffer")
            print("Estado del buffer:", buffer)
        consumo.release()  # Incrementa el semáforo, indicando que hay un item disponible para consumir
        time.sleep(1.5)  # Simulación de tiempo de producción

def consumidor():
    while True:
        consumo.acquire()  # Decrementa el semáforo, bloquea si no hay elementos para consumir
        with lock:
            # El consumidor elimina un ítem del buffer
            item = buffer.pop(0)
            print(f"Consumidor: Eliminó '{item}' del buffer")
            print("Estado del buffer:", buffer)
        produccion.release()  # Incrementa el semáforo, indicando que hay espacio disponible en el buffer
        time.sleep(1.5)  # Simulación de tiempo de consumo

# Crear los hilos productor y consumidor
hilo_productor = threading.Thread(target=productor)
hilo_productor2 = threading.Thread(target=productor)
hilo_consumidor = threading.Thread(target=consumidor)

# Iniciar los hilos
hilo_productor.start()
hilo_productor2.start()
hilo_consumidor.start()

# Esperar a que los hilos terminen (nunca ocurre ya que están en un bucle infinito)
hilo_productor.join()
hilo_productor2.join()
hilo_consumidor.join()