import threading
hilos = []
events = threading.Event()
nombre = "Resultado.txt"

def archivo(id, events, nombre):
    while True:
        # Espera a que el evento esté activado
        events.wait()
        
        # Una vez activado, escribir en el archivo
        msg = f"Proceso numero: {id}\n"
        with open(nombre, "a") as f:
            f.write(msg)  # Escribir en el archivo
        print(msg.strip())  # Mostrar el mensaje en pantalla

        # Limpiar el evento para que otros procesos esperen
        events.clear()
        break

#Asegurarse de que el archivo esté vacío al inicio
with open(nombre, "w") as f:
    pass

#Crear los hilos
for i in range(10):
    hilo = threading.Thread(target=archivo, args=(i, events, nombre))
    hilos.append(hilo)

#Iniciar los hilos
for hilo in hilos:
    hilo.start()

#Esperar a que todos los hilos terminen
for hilo in hilos:
    hilo.join()

print("Fin")