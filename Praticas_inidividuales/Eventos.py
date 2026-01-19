import threading

# Evento para controlar la escritura
evento = threading.Event()

# Función que ejecutará cada hilo
def escribir_archivo(id_proceso, evento, archivo):
    while True:
        # Espera a que el evento esté activado
        evento.wait()
        
        # Una vez activado, escribir en el archivo
        mensaje = f"Soy el proceso {id_proceso}\n"
        with open(archivo, "a") as f:
            f.write(mensaje)  # Escribir en el archivo
        print(mensaje.strip())  # Mostrar el mensaje en pantalla

        # Limpiar el evento para que otros procesos esperen
        evento.clear()
        break

# Nombre del archivo
nombre_archivo = "procesos_secuenciales.txt"

# Asegurarse de que el archivo esté vacío al inicio
with open(nombre_archivo, "w") as f:
    pass

# Crear los hilos
hilos = []
for i in range(1, 11):
    hilo = threading.Thread(target=escribir_archivo, args=(i, evento, nombre_archivo))
    hilos.append(hilo)

# Iniciar los hilos
for hilo in hilos:
    hilo.start()

# Control de los eventos para ejecutar cada hilo secuencialmente
for i in range(10):
    evento.set()  # Permitir que un proceso escriba
    while evento.is_set():  # Espera a que el proceso termine
        pass

# Esperar a que todos los hilos terminen
for hilo in hilos:
    hilo.join()

print(f"Todos los procesos han terminado. Revisa el archivo {nombre_archivo}.")
