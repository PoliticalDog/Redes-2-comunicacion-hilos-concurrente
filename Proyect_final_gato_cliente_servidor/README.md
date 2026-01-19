# Juego de Gato TCP

Proyecto para la asignatura Redes 2: un cliente y un servidor TCP que juegan gato (tic-tac-toe). Sirve para practicar sockets y el manejo de hilos en aplicaciones de red.

## Arquitectura
- **servidor**: escucha en la IP/puerto configurados, valida las jugadas del cliente y responde con su propia jugada aleatoria.
- **cliente**: se conecta al servidor, permite al usuario elegir dificultad y enviar jugadas.
- El flujo se disenio para ser extensible a escenarios con hilos (ej. un hilo por cliente), aunque en esta version ambos programas corren en un unico hilo principal.

## Requisitos
- Python 3.9+ (probado en Windows).
- Librerias estandar y `numpy` para manejar el tablero.

## Archivos principales
- `servidor_gato_final.py`: logica del servidor TCP y las jugadas del servidor.
- `clienten_gato_final.py`: interfaz de linea de comandos del cliente.

## Ejecucion rapida
1) Instala dependencias:
```bash
pip install numpy
```
2) En la maquina del servidor, edita `HOST` y `PORT` en `servidor_gato_final.py` y ejecuta:
```bash
python servidor_gato_final.py
```
3) En la maquina del cliente, ejecuta:
```bash
python clienten_gato_final.py
```
4) Ingresa la IP/puerto del servidor, elige dificultad (1 principiante, 2 avanzado) y juega introduciendo coordenadas (ej. A1, B2).

## Funcionamiento del juego
- Dificultad 1 usa tablero 3x3; dificultad 2 usa tablero 5x5.
- El cliente envia cada jugada al servidor; el servidor valida, marca el tablero y responde con su jugada aleatoria.
- El servidor informa al cliente el estado: gano cliente ("1"), gano servidor ("2"), empate ("3") o turno continuo con su jugada ("0,<coord>").
- Si la posicion ya esta ocupada, el servidor solicita repetir la jugada.

## Extension con hilos
- Para admitir multiples clientes simultaneos, crea un hilo por conexion despues de `accept()` en el servidor y maneja cada partida de forma aislada.
- Asegura proteccion de recursos compartidos si se agrega estado global.

## Notas
- Ajusta el valor de `HOST` al de la interfaz de red correcta del servidor.
- Usa puertos abiertos y permitidos por el firewall.
- Este codigo es demostrativo para practicas de redes; no implementa autenticacion ni cifrado.
