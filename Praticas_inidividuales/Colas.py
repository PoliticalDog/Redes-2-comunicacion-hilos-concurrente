import threading
import time
import queue

# Definimos el tamaño máximo del buffer
buffer_max_size = 10
buffer = []  # Lista para almacenar los productos

# Definir un Lock para proteger el acceso a la lista (buffer)
lock = threading.Lock()

# Colas para almacenar los hilos productores y consumidores
cola_productores = queue.Queue()
cola_consumidores = queue.Queue()

def productor(id_productor):
    while True:
        with lock:
            # Solo agregar el producto si el buffer no está lleno
            if len(buffer) < buffer_max_size:
                buffer.append("1")  # Agrega un ítem al buffer
                print(f"Productor {id_productor}: Agregó '1' al buffer")
                print("Estado del buffer:", buffer)
            else:
                print("Buffer lleno")
        time.sleep(1.5)  # Simulación de tiempo de producción

def consumidor(id_consumidor):
    while True:
        with lock:
            # Solo consumir si hay elementos en el buffer
            if len(buffer) > 0:
                item = buffer.pop(0)  # Elimina un ítem del buffer
                print(f"Consumidor {id_consumidor}: Eliminó '{item}' del buffer")
                print("Estado del buffer:", buffer)
            else:
                print("Buffer Vacío")
        time.sleep(1.5)  # Simulación de tiempo de consumo

# Función para crear hilos de productores
def crear_productores(num_productores):
    for i in range(num_productores):
        hilo_productor = threading.Thread(target=productor, args=(i+1,))
        cola_productores.put(hilo_productor)  # Guardamos el hilo en la cola
        hilo_productor.start()  # Iniciamos el hilo productor

# Función para crear hilos de consumidores
def crear_consumidores(num_consumidores):
    for i in range(num_consumidores):
        hilo_consumidor = threading.Thread(target=consumidor, args=(i+1,))
        cola_consumidores.put(hilo_consumidor)  # Guardamos el hilo en la cola
        hilo_consumidor.start()  # Iniciamos el hilo consumidor

# Crear los hilos productores y consumidores
crear_productores(3)  # Crear 2 hilos productores
crear_consumidores(2)  # Crear 1 hilo consumidor