# Arquitectura experimental

Se copiaron localmente plan.py, archive.py, errors.py, store.py y el DDL de INV-04.3. El motor nuevo conserva el contrato de archivos, la tabla de versiones, los checkpoints, el almacenamiento de argumentos y el histórico de respuestas. Se redujeron los reintentos a errores explícitos permitidos de lecturas y se agregaron cuatro tablas. deadlines fija los plazos, ledger registra coste y duración por UUID, staged conserva la huella conjunta de los dos archivos de preparación y events documenta decisiones y recuperación.

| Módulo | Función |
|---|---|
| src/motor.py | Selección por obligatoriedad, prioridad y dependencias, reserva transaccional, ejecución por tandas y confirmación ordenada por finalización |
| src/pool.py | Un trabajador asíncrono propietario de cada sesión SDK, inicialización, catálogo, captura HTTP, timeout y cierre |
| src/timing.py | Tiempo UTC, estimación, estadísticas y simulador de eventos discretos |
| src/carry.py | Transferencia explícita de pendientes puros a una ventana nueva |
| src/plan.py y src/errors.py | Identidad estable, plan inmutable y clasificación de errores |
| src/archive.py y src/store.py | JSON con base64, SHA-256, sincronización de archivos, SQLite y parches de versiones |
| tests/mock.py | Servidor HTTP en 127.0.0.1 con identidad MCP, registro de métodos y simulación de fallos |
| tests/scenarios.py | Planes, reloj y fallos inyectados, proyección sintética |
| tests/run.py y tests/report.py | Ejecución y auditoría desde otro proceso con SQLite en modo lectura |
| tests/next_window.py y tests/regression.py | Traspaso controlado y baterías previas en copias aisladas |

Cada trabajo declara id, grupo, dependencias, obligatoriedad, prioridad, coste, duración, vencimiento y política de caché. El manifiesto plan.json de cada escenario es la configuración efectiva. Los grupos identifican entidades, historiales, colectivos, individuales, alineaciones y complementos ficticios. Una dependencia ausente bloquea el trabajo. La prioridad se aplica dentro de cada clase de obligatoriedad entre candidatos disponibles. Una ejecución solo es completa si todos sus trabajos terminaron correctamente o se reutilizaron.

Cada base tiene un escritor. Los trabajadores pueden capturar archivos diferentes, pero no escriben en SQLite. Un BEGIN IMMEDIATE descuenta unidades y una plaza de ventana por intento antes de la red. Se distingue el UUID estable del intento del id JSON-RPC local de sesión. El proveedor de prueba refleja el UUID en _meta. La consulta local de caché no genera tráfico. Una sesión por intento y una persistente usan el mismo protocolo. El pool usa una sesión independiente por trabajador y barrera entre tandas. No multiplexa cuatro peticiones dentro de una misma sesión.

Las respuestas se conservan en JSON y BLOB. Los preparados se verifican contra su huella externa antes de reusar. Si no cuadran, se aíslan los archivos y se marca incertidumbre. El banco guarda testigos previos a las inyecciones para auditar la corrupción. El recuperador no usa esos testigos para reconstruir datos. Un fallo ENOSPC inducido durante la transacción provoca rollback y permite recuperar el preparado válido. Una caída antes de finalizar el preparado no justifica un nuevo envío.

La plantilla usa una base por ejecución y no coordina cuotas entre bases independientes. La transferencia a otra ventana en tests/next_window.py concede un presupuesto nuevo de forma explícita solo en el simulador. No mueve intentos inciertos, fallidos ni programados como reintento. No se ensayó contabilidad comercial compartida entre ventanas. La arquitectura no utiliza servicios de IA.
