import threading
import time
import queue

# Definimos el tamaño máximo del buffer y el buffer en sí (usamos una cola)
buffer_max_size = 10
buffer = queue.Queue(maxsize=buffer_max_size)  # Cola con límite de tamaño

def productor():
    while True:
        if buffer.full:
            print("Buffer lleno")
            time.sleep(3)
            continue
        # Espera hasta que haya espacio disponible en el buffer (la cola)
        buffer.put("1")  # Agrega un item al buffer (si el buffer está lleno, espera)
        print("Productor: Agregó '1' al buffer")
        print("Estado del buffer:", list(buffer.queue))  # Mostrar el contenido de la cola
        time.sleep(1.5)  # Simulación de tiempo de producción

def consumidor():
    while True:
        if buffer.empty:
            print("Buffer vacío")
            time.sleep(3)
            continue
        # Espera hasta que haya un ítem disponible en el buffer (la cola)
        item = buffer.get()  # Elimina un item del buffer (si está vacío, espera)
        print(f"Consumidor: Eliminó '{item}' del buffer")
        print("Estado del buffer:", list(buffer.queue))  # Mostrar el contenido de la cola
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