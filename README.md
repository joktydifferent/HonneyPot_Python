# HonneyPot_Python
.0.

¿Qué hace el script?
Es un honeypot SSH minimalista. Abre un socket en el puerto 2222, espera conexiones, responde con un banner que imita a OpenSSH en Ubuntu (para que parezca un servidor real) y registra la IP, la hora y los datos que envía el cliente antes de cerrar la conexión.

Puntos técnicos clave:
Usa socket.AF_INET + socket.SOCK_STREAM → TCP estándar
server.listen(5) → cola de hasta 5 conexiones pendientes
El banner SSH-2.0-OpenSSH_8.2p1 Ubuntu-4ubuntu0.5\r\n es el saludo real que usaría un servidor SSH legítimo
Solo captura los primeros 1024 bytes del cliente, que en un handshake SSH real sería el identificador del cliente

Limitaciones del script actual:
Es single-threaded: si llega una segunda conexión mientras procesa la primera espera
No guarda logs en archivo todo va a la terminal
No hay manejo de errores (si el cliente corta abruptamente, puede lanzar una excepción)
