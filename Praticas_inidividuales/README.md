# Prácticas Individuales - Redes 2

Este directorio contiene prácticas individuales que cubren conceptos fundamentales de **programación concurrente**, **comunicación en red** y **sincronización de hilos** en Python.

## 📋 Contenido de las Prácticas

### 1. **Comunicación TCP/IP**

#### 1-echo-client.py
- **Tema**: Cliente TCP básico
- **Conceptos**: Sockets, conexión cliente-servidor, protocolo TCP
- **Descripción**: Implementa un cliente TCP que se conecta a un servidor, envía un mensaje y recibe una respuesta echo
- **Funcionalidades**: Crear sockets AF_INET, establecer conexión, enviar/recibir datos

#### 2-echo-server.py
- **Tema**: Servidor TCP básico
- **Conceptos**: Servidor de red, vinculación de puertos, escucha de conexiones
- **Descripción**: Implementa un servidor TCP que escucha en un puerto, acepta conexiones y responde con echo
- **Funcionalidades**: Bindear socket a dirección/puerto, escuchar conexiones, manejar clientes

---

### 2. **Sincronización con Threads**

#### Sincronización hilos.py
- **Tema**: Sincronización básica de hilos con Condition Variables
- **Conceptos**: `threading.Condition()`, `wait()`, `notifyAll()`, secciones críticas
- **Descripción**: Demuestra cómo un productor notifica a consumidores sobre disponibilidad de recursos
- **Funcionalidades**: Usar variables de condición para coordinar hilos

#### SincronizaciónEventos.py
- **Tema**: Eventos para ejecución secuencial de procesos
- **Conceptos**: `threading.Event()`, `set()`, `clear()`, `wait()`, I/O con archivos
- **Descripción**: Controla la ejecución secuencial de 10 hilos que escriben en un archivo
- **Funcionalidades**: Usar eventos para sincronizar el orden de ejecución

#### Eventos.py
- **Tema**: Uso de eventos para sincronización
- **Conceptos**: Eventos, threads, escritura en archivos
- **Descripción**: Similar a SincronizaciónEventos.py, implementa hilos que escriben secuencialmente

---

### 3. **Sincronización Productor-Consumidor**

#### Semaforos.py
- **Tema**: Patrón Productor-Consumidor con Semáforos
- **Conceptos**: `threading.Semaphore()`, `acquire()`, `release()`, locks, buffer finito
- **Descripción**: Implementa productor(es) y consumidor(es) compartiendo un buffer protegido
- **Funcionalidades**: 
  - Semáforo de producción para controlar espacio disponible
  - Semáforo de consumo para controlar elementos disponibles
  - Lock para proteger acceso al buffer

#### Colas.py
- **Tema**: Productor-Consumidor con Locks y Listas
- **Conceptos**: `threading.Lock()`, buffer compartido, sincronización manual
- **Descripción**: Productor(es) y consumidor(es) sincronizados con locks sobre una lista compartida
- **Funcionalidades**: Proteger buffer con locks, verificar condiciones antes de actuar

#### Productor-Consumidor-Colas.py
- **Tema**: Productor-Consumidor con Cola Thread-Safe
- **Conceptos**: `queue.Queue()`, sincronización automática, maxsize
- **Descripción**: Implementa el patrón productor-consumidor usando `queue.Queue` que maneja sincronización automáticamente
- **Funcionalidades**: Cola con límite de tamaño, sincronización transparente

#### Bufer_lista.py
- **Tema**: Buffer usando lista compartida
- **Descripción**: Variante del patrón productor-consumidor con sincronización de buffer

---

### 4. **Servidores Multifuncionales**

#### ServidorMulti_Funcional.py
- **Tema**: Servidor TCP multicliente con threads
- **Conceptos**: Threads para manejar múltiples clientes concurrentemente
- **Descripción**: Servidor que acepta múltiples clientes simultáneamente, cada uno manejado por un thread

#### ServerCasiFull.py
- **Tema**: Servidor más completo con funcionalidades adicionales
- **Descripción**: Versión mejorada del servidor multifuncional con más características

#### ClienteMulti_Funcional.py
- **Tema**: Cliente multifuncional (Tic-Tac-Toe)
- **Conceptos**: Lógica de juego, comunicación con servidor, numpy para tableros
- **Descripción**: Implementa un cliente para juego de Tic-Tac-Toe que se conecta a un servidor
- **Funcionalidades**: Validación de movimientos, verificación de ganador, comunicación cliente-servidor

---

### 5. **Pool de Conexiones**

#### Pool de Conexiones.py
- **Tema**: Patrón de Pool de Conexiones
- **Conceptos**: Reutilización de conexiones, threads, locks, límite de conexiones simultáneas
- **Descripción**: Implementa un pool que gestiona y reutiliza un número limitado de conexiones
- **Funcionalidades**:
  - Agregar/eliminar conexiones del pool
  - Thread-safe con locks
  - Limite máximo de conexiones simultáneas

---

### 6. **Utilidades**

#### DiasVividos.py
- **Tema**: Cálculo y utilidades
- **Descripción**: Práctica adicional con cálculos

---

## 🔑 Conceptos Clave Cubiertos

### Concurrencia
- **Threads**: Creación y gestión de hilos
- **Locks**: `threading.Lock()` para proteger secciones críticas
- **Semáforos**: Control de acceso a recursos limitados
- **Condition Variables**: `threading.Condition()` para coordinación
- **Events**: `threading.Event()` para señalización

### Patrones de Diseño
- **Productor-Consumidor**: Coordinación entre hilos productor y consumidor
- **Pool de Conexiones**: Reutilización eficiente de conexiones

### Redes
- **Sockets TCP**: `socket.AF_INET`, `socket.SOCK_STREAM`
- **Servidor**: `bind()`, `listen()`, `accept()`
- **Cliente**: `connect()`, `sendall()`, `recv()`
- **Protocolos**: TCP/IP, comunicación bidireccional

### Estructuras de Datos
- **Listas**: Buffers compartidos
- **Colas**: `queue.Queue()` thread-safe

---

## 🚀 Cómo Ejecutar

### Ejemplo 1: Echo Server y Client
```bash
# Terminal 1 - Ejecutar servidor
python 2-echo-server.py

# Terminal 2 - Ejecutar cliente
python 1-echo-client.py
```

### Ejemplo 2: Semáforos (Productor-Consumidor)
```bash
python Semaforos.py
```

### Ejemplo 3: Eventos
```bash
python SincronizaciónEventos.py
```

---

## 📝 Notas Importantes

- La mayoría de scripts de servidor-cliente requieren **dos terminales diferentes** para ejecutar
- Los scripts de concurrencia con threads infinitos necesitan **Ctrl+C** para detener
- Algunos scripts crean archivos (ej: `procesos_secuenciales.txt`)
- La sincronización adecuada es **crítica** para evitar race conditions
