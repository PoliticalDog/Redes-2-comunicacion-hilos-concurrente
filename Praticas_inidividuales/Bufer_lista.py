import threading
import time

# Definimos el tamaño máximo del buffer y el buffer en sí
buffer_max_size = 10
buffer = []
lock = threading.Condition()

def productor():
    while True:
        with lock:
            if len(buffer) < buffer_max_size:
                buffer.append("1")
                print("Productor: Agregó '1' al buffer")
                print("Estado del buffer:", buffer)
                lock.notify()
            else:
                print("Productor: Esperando, buffer lleno")
                while not lock.notify:
                    lock.wait
            #print("Estado del buffer:", buffer)
        time.sleep(1.5)  # Simulación de tiempo de producción

def consumidor():
    while True:
        with lock:
            if len(buffer) > 0:
                item = buffer.pop(0)
                print(f"Consumidor: Eliminó '{item}' del buffer")
                print("Estado del buffer:", buffer)
                lock.notify()
            else:
                print("Consumidor: Esperando, buffer vacío")
                while not lock.notify:
                    lock.wait()
            #print("Estado del buffer:", buffer)
        time.sleep(1.5)  # Simulación de tiempo de consumo

# Crear los hilos productor y consumidor
hilo_productor = threading.Thread(target=productor)
hilo_productor2 = threading.Thread(target=productor)
hilo_consumidor = threading.Thread(target=consumidor)

# Iniciar los hilos
hilo_consumidor.start()
hilo_productor.start()
hilo_productor2.start()

# Esperar a que los hilos terminen (nunca ocurre ya que están en un bucle infinito)
hilo_productor.join()
hilo_consumidor.join()
