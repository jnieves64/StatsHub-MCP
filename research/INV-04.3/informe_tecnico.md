# INV-04.3 · Motor independiente de extracción y persistencia

**Aprobado para el alcance sintético.** El 14 de diciembre de 2026 en Bogotá se completaron 16 pruebas obligatorias, dos cortes complementarios y las doce pruebas anteriores en una copia aislada. La ejecución de referencia es [20261215T011250702257Z](evidencias/20261215T011250702257Z/) en UTC. Las carpetas anteriores corresponden a desarrollo y a una primera batería sin EX-02. Los totales siguientes se refieren solo a la ejecución de referencia.

## Resultados y alcance

El motor usa Streamable HTTP con respuesta JSON en 127.0.0.1, SDK MCP Python, archivos JSON y SQLite local. Cada invocación de herramienta lleva un UUID único que también registra el servidor. El lector independiente PID 57872 verificó integridad SQLite, claves foráneas, argumentos, huellas del cuerpo y versiones. Las 16 pruebas principales enviaron 68 llamadas y recibieron 67 cuerpos. Al incluir EX-01 y EX-02 son 70 envíos, 68 cuerpos recibidos y 68 persistidos. Faltan deliberadamente el cuerpo del timeout y el de la interrupción anterior a la respuesta. No se generaron cuerpos sustitutos. Las llamadas de inicialización y catálogo no entran en la cuota de esta prueba.

| Prueba | Resultado observado | Estado |
|---|---|---|
| PT-13 | Transporte, captura, proyección y persistencia de una versión | Aprobada |
| PT-14 | Dos órdenes equivalentes y cuatro variaciones distintas | Aprobada |
| PT-15 | Edad 5 s con TTL 10 s, un envío y un acierto local | Aprobada |
| PT-16 | Envíos en 100, 110 y 111 por inicio, vencimiento y actualización forzada | Aprobada |
| PT-17 | Ventana de 10 s, dos cargos en 100, bloqueo en 109 y tercero en 110 | Aprobada |
| PT-18 | Máximo 3 con reserva 1, dos cargos y dos pendientes | Aprobada |
| PT-19 | El reinicio conserva ambos cargos y no emite nuevas solicitudes | Aprobada |
| PT-20 | Herramienta, protocolo, 400, 429, 503, timeout e inválida distinguidos | Aprobada |
| PT-21 | Siete envíos, tres reintentos y último trabajo atendido | Aprobada |
| PT-22 | Corte real tras confirmar 23 de 30, siete pendientes | Aprobada |
| PT-23 | Siete envíos adicionales, treinta registros distintos | Aprobada |
| PT-24 | Transacción interrumpida, base íntegra y recuperación local | Aprobada |
| PT-25 | Dos procesos, dos respuestas y una sola versión | Aprobada |
| PT-26 | Tres revisiones recuperadas y conflicto conservado | Aprobada |
| PT-27 | El valor extra 8 sobrevive a parches parciales y se preservan nulos | Aprobada |
| PT-28 | Python desde PowerShell y proceso hijo autónomo con código 0 | Aprobada |
| EX-01 | Cuerpo recibido antes del corte, archivado sin aplicar cambios ni reenviar | Aprobada |
| EX-02 | Aceptación registrada por el servidor, sin cuerpo ni reenvío | Aprobada |

[Resultados JSON](resultados.json) y [matriz CSV](matriz_pruebas.csv) incluyen condiciones, expectativas, resultados, métricas, duración y rutas por prueba. Los contadores de envío de PT-19 y PT-23 son incrementales. El número planificado en reanudaciones indica trabajos pendientes y no debe sumarse al del plan inicial. Los tiempos de escenarios agrupados miden el trabajo del proceso ya iniciado. Los de escenarios con reinicios incluyen arranque y cierre. No son latencias comparables de proveedor.

## Integridad, consumo y recuperación

Las 68 capturas coinciden por SHA-256 con los cuerpos JSON que preparó el servidor. El lector cotejó base64 y BLOB, y comparó los modelos disponibles con result o error del sobre. Esta verificación cubre los cuerpos de aplicación, no los paquetes de red. Hubo dos reutilizaciones y ningún exceso de los límites probados. El reloj virtual evita esperas por cuota. PT-21 verificó Retry-After de siete segundos en 100, 107 y 114. La operación marcada como modificadora recibió 503 una vez. Una lectura posterior recibió 503 y un reintento. La reserva dejó presupuesto para el cuarto trabajo y el reintento restante quedó pendiente. Los límites se aplican por base, incluso tras reinicio. Las políticas son sintéticas y no representan condiciones comerciales.

Las salidas deliberadas usan os._exit(77) en procesos hijos. PT-24 utilizó su propia base. Tras el corte, integrity_check devolvió ok, con un cargo previo y cero respuestas, versiones o checkpoints confirmados. El segundo proceso recuperó la respuesta preparada en JSON y confirmó una sola versión sin repetir la llamada. En EX-02 el servidor escribió la marca de aceptación antes de que el hijo terminara. El estado uncertain conserva el cargo y bloquea reenvíos automáticos. EX-01 permite rescatar el cuerpo sin una interpretación final confirmada. Ambos casos requieren conciliación independiente antes de decidir otra acción.

PT-26 y PT-27 produjeron cuatro actualizaciones en total sobre bases separadas. Cinco recepciones idénticas en toda la batería no crearon revisiones nuevas. Se recuperaron las revisiones con nota nula, luego 5 y nuevamente nula, y valor 1, 2 y 2. El intento con base obsoleta conservó su respuesta sin cambiar el vigente. Se comprobaron cero duplicados vigentes y unicidad de las correlaciones.

## Regresión y aislamiento

Se copió el banco INV-04.2 dentro de la ejecución, ajustando solo la ruta de lectura de los siete originales para la profundidad adicional. Se copió su referencia INV-04.1 y se verificó igualdad de fixtures regenerados. La regresión aislada tuvo 41 llamadas, 41 coincidencias semánticas, canónicas y de cuerpo, y 43 entidades únicas. No se mezcla con los contadores de INV-04.3.

Las 196 huellas corresponden a siete archivos estables y 189 de las dos investigaciones anteriores. Los manifiestos inicial, previo y posterior coinciden por archivo. No se ejecutó main.py ni se accedió a StatsHub, OAuth, credenciales, APIs, servicios externos o servicios de IA. No hubo instalaciones, cambios globales, commits ni publicación. La comprobación de aislamiento se basa en el código y las operaciones realizadas, sin auditoría de red del sistema operativo.

## Reproducción independiente

Ejecutar en PowerShell con el entorno existente y los dos directorios de investigación anteriores presentes. No se necesita activar el entorno ni mantener abierto el editor.

```powershell
Set-Location 'C:\Users\pc\StatsHub-MCP'
.\.venv\Scripts\python.exe -B .\research\INV-04.3\tests\bateria.py
if ($LASTEXITCODE -ne 0) { throw 'Falló INV-04.3' }
Import-Csv .\research\INV-04.3\matriz_pruebas.csv | Format-Table prueba,estado,enviadas,recibidas,persistidas,reintentos
$r = Get-Content .\research\INV-04.3\resultados.json -Raw -Encoding UTF8 | ConvertFrom-Json
$r.regresion
$r.fecha_utc
```

El comando abre y cierra el simulador, genera una carpeta UTC, ejecuta hijos y regresión, y actualiza los resúmenes superiores al concluir. Si falla, revisar el código de salida y los archivos process de la carpeta nueva. No usar optimización -O. Se necesitan acceso al intérprete, escritura local y permisos de loopback.

## Límites y próximos pasos

El banco evalúa un escritor secuencial por base. No cubre concurrencia de escritores, caída eléctrica, disco lleno, corrupción de archivos preparados, expiración de credenciales, SSE ni datos reales. La clasificación de errores de transporte y el soporte de Retry-After con fecha requieren pruebas adicionales. El presupuesto es conservador mientras no se conozca la recepción remota. El reloj de admisión de 3600 segundos por invocación no garantiza completar una carga real en una hora. Abrir una sesión por intento introduce coste de tiempo. No hay garantía de ejecución remota exactamente una vez.

Se recomienda una siguiente prueba local de capacidad con latencias, sesiones reutilizables, cuotas variables, reanudación con plazo absoluto y un margen explícito para cierre. Medir percentiles y número de trabajos completos antes de fijar un volumen operativo. La reutilización real dependerá de las condiciones del proveedor. Véanse [arquitectura](arquitectura.md), [esquema](esquema.sql) y [fuentes](fuentes.md).
