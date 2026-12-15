# Arquitectura · INV-04.3

El motor se ejecuta en un proceso escritor por base y admite lectores independientes. La unidad de presupuesto es un intento de herramienta. La inicialización de sesión y el descubrimiento del catálogo generan tráfico local adicional. Todo el código operativo usa Python, la biblioteca estándar, mcp y httpx2 ya instalados.

| Componente | Responsabilidad y dependencias |
|---|---|
| src/plan.py · schedule | Persiste trabajos ordenados y comprueba la estabilidad del plan por ejecución. Usa SQLite y JSON. |
| src/plan.py · Policy y Clock | Decide admisión según el libro de intentos, máximo acumulado, ventana móvil, reservas y tiempo. El reloj se inyecta. |
| src/transport.py · LocalHTTP | Abre una sesión SDK por intento en loopback, desactiva proxies de entorno y ejecuta call_tool. Captura solo respuestas de herramientas. |
| src/archive.py · Archive.capture | Guarda el cuerpo HTTP recibido por httpx2 en base64, estado, Retry-After, UUID y SHA-256. No almacena cabeceras de autorización. |
| src/archive.py · write y stage | Escribe JSON temporal, sincroniza el archivo y lo reemplaza. El archivo ready contiene la interpretación del SDK. |
| src/engine.py · execute | Orquesta caché, admisión, ejecución y reintentos secuenciales. Depende del plan y el almacén. |
| src/store.py · connect y finish | Inicializa esquema, confirma respuesta, estado y checkpoint en una transacción. |
| src/store.py · merge | Aplica parches superficiales mediante un proyector externo y comprueba revisión de base. |
| src/errors.py | Clasifica errores transitorios y calcula esperas con segundos, fecha HTTP o retroceso exponencial. |
| src/engine.py · recover | Reprocesa resultados preparados sin contactar al servidor o aparta intentos inciertos. |
| tests/ | Adaptador sintético, reloj virtual, servidor, procesos de corte y auditoría desde el padre. |

## Interfaces

execute recibe conexión, archivo, transporte, reloj, política, nombre de ejecución, lista de especificaciones, proyector y gancho opcional. Cada especificación declara provider, tool, args y context. read_only solo habilita reintentos y caché cuando vale explícitamente true. ttl expresa segundos, force evita reutilización. El transporte implementa call(spec,key) asíncrono, captura el cuerpo con Archive y devuelve error y model. El proyector produce tuplas de clave de negocio con ámbito, parche y revisión esperada opcional. El valor por defecto no genera registros. Para integrar otro proveedor se sustituyen transporte y proyector. El almacenamiento desconoce campos deportivos.

## Modelo SQLite

- runs conserva política, tiempo de inicio y estado. jobs contiene especificación, orden, identidad, estado y referencia al intento que suministra el resultado. Una reutilización apunta al original sin duplicar el cuerpo.
- attempts registra UUID, secuencia, instante de cargo, resultado, error y momento de reintento. responses conserva BLOB original y modelo por separado. checkpoints identifica cada trabajo terminal, incluidos fallos expresos.
- versions conserva una fila por entidad y revisión, huella, valor completo y procedencia. current_records selecciona la revisión máxima. consumption deriva contadores del historial para evitar desajustes. Véase [DDL](esquema.sql).
- La identidad usa SHA-256 de una lista JSON con proveedor, herramienta, argumentos y contexto. UTF-8, claves ordenadas, separadores compactos, sin NaN. Se conserva el orden de listas y se distingue ausencia de nulo. La vigencia exige edad menor que TTL. El valor por defecto desactiva reutilización. El contexto debe separar cuentas, permisos y versiones sin incluir secretos.
- Un parche reemplaza las claves presentes, incluidos nulos explícitos. Las ausentes sobreviven. Los objetos anidados se reemplazan completos. Un conflicto revierte todos los parches de la respuesta mediante SAVEPOINT y conserva cuerpo y error. No hay borrado automático de entidades.

## Fallos y consumo

La reserva de cargo se confirma antes del transporte bajo BEGIN IMMEDIATE. Una ventana cuenta cargos posteriores al límite inferior. La reserva fija reduce ambos topes. En reintentos también se protege un cargo acumulado por trabajo pendiente de la misma ejecución. Los trabajos que no caben quedan pendientes o en retry. La espera por 429 se comparte en la base. Se recomienda una base por ámbito de cuota. Con reloj real se evalúa un horizonte de admisión de 3600 s por invocación. No corta una llamada en curso ni garantiza la duración total.

Los códigos 408, 429, 500, 502, 503, 504, timeout y transporte son candidatos a reintento de lectura. Errores de herramienta, protocolo, validación y conflictos terminan el trabajo. La prueba HTTP utiliza 400, 429 y 503. El cliente conserva el cargo incluso si falla antes de confirmar el envío. Solo el simulador permite comprobar recepción remota por UUID.

pending indica que no se ha reservado un intento. dispatching sin ready se convierte en uncertain al reabrir el mismo plan. Se conserva el cuerpo disponible y se requiere conciliación externa. Con ready válido se reconstruye la transacción local. Los fallos SQLite se propagan al llamador para detener la ejecución. El reinicio vuelve a procesar la parte pendiente. No existe confirmación distribuida entre el servidor y SQLite ni garantía de ejecución exactamente una vez.
