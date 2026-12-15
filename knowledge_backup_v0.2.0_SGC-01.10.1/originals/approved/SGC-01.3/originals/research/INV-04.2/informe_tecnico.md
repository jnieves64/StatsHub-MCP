# INV-04.2 · Transferencia programática con el SDK Python

**Aprobación completa del alcance sintético de la arquitectura A.** El 14 de diciembre de 2026 en Bogotá se ejecutaron las doce pruebas con Python 3.15.3, mcp 2.3.0 y httpx2 2.18.1. La aplicación experimental funciona desde PowerShell con el entorno existente. No requiere agentes, credenciales, servicios externos, dependencias adicionales ni intervención durante la ejecución.

## Ejecución de referencia

[20261215T010214663055Z](evidencias/20261215T010214663055Z/) usa UTC. El escritor PID 39336 cerró la base y el servidor antes de lanzar el lector PID 18016. Otra ejecución directa del verificador, PID 57660, confirmó el resultado. El JSON refleja la última verificación. Los informes de nivel superior se actualizan al repetir el banco. Cada nueva batería crea un directorio propio con su historial.

| Prueba | Evidencia | Estado | Llamadas | Respuestas revisadas | Filas esperadas/recibidas/persistidas | ms de llamadas |
|---|---|---|---:|---:|---:|---:|
| PT-01 | Texto con marcador final | APROBADA | 1 | 1 | 0/0/0 | 8.205 |
| PT-02 | Estadísticas estructuradas | APROBADA | 1 | 1 | 2/2/2 | 5.59 |
| PT-03 | Tipos, cero, nulo y clave ausente | APROBADA | 1 | 1 | 2/2/2 | 5.147 |
| PT-04 | Listas y objetos anidados | APROBADA | 1 | 1 | 2/2/2 | 4.916 |
| PT-05 | Unicode, escapes y saltos | APROBADA | 1 | 1 | 0/0/0 | 5.034 |
| PT-06 | Metadatos _meta | APROBADA | 1 | 1 | 2/2/2 | 4.587 |
| PT-07 | isError y error JSON-RPC | APROBADA | 2 | 2 | 0/0/0 | 9.184 |
| PT-08 | Volumen decimal | APROBADA | 3 | 3 | 0/0/0 | 28.061 |
| PT-09 | Secuencia correlacionada | APROBADA | 20 | 20 | 20/20/20 | 94.627 |
| PT-10 | Cinco páginas de datos | APROBADA | 5 | 5 | 15/15/15 | 22.698 |
| PT-11 | Relectura independiente | APROBADA | 0 | 41 | 58/58/58 | 0 |
| PT-12 | Repetición de páginas | APROBADA | 5 | 5 | 15/15/15 | 21.796 |

PT-11 revisa toda la batería tras cerrar SQLite, incluida PT-12. No genera llamadas ni se suma de nuevo al total. Una fila es un elemento de structuredContent.registros. Texto, sobres de error y objetos auxiliares quedan en el historial íntegro aunque aporten cero filas.

## Integridad y rendimiento

- 41 de 41 respuestas coinciden semánticamente y en JSON canónico. Se compararon recursivamente conjuntos de claves, tipos exactos, valores y orden de listas. El booleano se distingue del entero. Se conserva la diferencia entre ausencia y null. Cero diferencias o truncamientos detectados.
- 58 de 58 apariciones recuperadas y persistidas en 41 entradas históricas. Hay 43 claves únicas, con 15 repeticiones deliberadas y cero duplicados en la tabla normalizada. Los 15 registros de PT-10 vuelven en PT-12 con las mismas huellas por página.
- 209,845 ms acumulados en call_tool y 5,118 ms por llamada de media. La ejecución del escritor duró 1.389,109 ms con preparación, archivos, base y cierre, sin incluir la verificación posterior. Se usó perf_counter y la captura HTTP está incluida en la latencia. Es una medición local individual.
- PT-08 verificó 10.000, 100.000 y 1.000.000 bytes de resultado canónico. Los cuerpos JSON-RPC midieron 10.046, 100.046 y 1.000.046 bytes. No apareció un límite en ese intervalo. El parámetro observado max_sse_event_size de 1.048.576 corresponde a eventos SSE. La prueba utilizó application/json y no evaluó SSE ni el máximo absoluto.

## Procedimiento y evidencia

El simulador limitado a 127.0.0.1 y puerto efímero implementa el subconjunto JSON-RPC de Streamable HTTP necesario para inicialización, notificación, catálogo y llamadas. No usa proxies del entorno. El SDK real negoció 2025-11-25. Los [casos sintéticos](fixtures/casos.json) se generan y cotejan antes de iniciar la sesión. El servidor lee una copia independiente. El cliente recibe apenas el resultado de call_tool para serializarlo. Los valores esperados solo sirven al simulador y al cotejo.

El catálogo se dividió en dos respuestas tools/list enlazadas por nextCursor. La herramienta pagina usa el argumento pagina y el valor siguiente del resultado anterior para obtener cinco páginas de tres registros. Son mecanismos independientes. PT-09 espera cada llamada antes de iniciar la siguiente y verifica orden, argumentos e identificador JSON-RPC. PT-07 devuelve un CallToolResult con isError verdadero y en otra solicitud invoca una herramienta inexistente que genera -32602. El SDK lanza MCPError y se guarda su ErrorData. Ambas respuestas fueron esperadas.

En cada directorio de ejecución, server.jsonl registra solicitudes y horas UTC. El identificador rpc de resultados.json enlaza los archivos numerados request, sent, received y model. Los dos cuerpos HTTP se capturaron antes del análisis del SDK y coincidieron byte a byte en 41 casos. Esto cubre el cuerpo JSON sin compresión observado por httpx2, excluye cabeceras y tramas TCP. El archivo model contiene el resultado o error serializado directamente por model_dump_json con by_alias=True y exclude_unset=True para conservar claves explícitas sin introducir valores predeterminados. Se registraron la clase y los campos establecidos del modelo. No se atribuye identidad binaria al modelo frente al sobre.

La representación canónica usa json.dumps con sort_keys=True, ensure_ascii=False, allow_nan=False, separadores coma y dos puntos sin espacios y UTF-8 sin BOM. Se mantienen arreglos y puntos de código Unicode. Se calcula SHA-256 del objeto de resultado o error y del cuerpo recibido por separado. Los tamaños esperados y recibidos de la matriz corresponden al objeto canónico. Cada consulta registra además tamaños del cuerpo y modelo, claves superiores y diferencias por ruta.

Cada transacción escribe historial y datos en datos.sqlite. La clave primaria id evita repeticiones y se comprueba el valor completo tras cada inserción para rechazar conflictos divergentes. La idempotencia se comprobó dentro de una misma base. El lector de solo lectura ejecuta integrity_check, compara el historial con los archivos del modelo y contrasta todas las claves y valores con los casos originales. Se conserva el historial en disco entre baterías mediante directorios independientes.

## Reproducción desde PowerShell

Ejecutar con el entorno ya instalado, sin activar el entorno ni abrir herramientas de desarrollo.

```powershell
Set-Location 'C:\Users\pc\StatsHub-MCP'
.\.venv\Scripts\python.exe -B .\research\INV-04.2\scripts\banco.py
if ($LASTEXITCODE -ne 0) { throw 'Falló la batería' }
.\.venv\Scripts\python.exe -B .\research\INV-04.2\scripts\banco.py verificar
if ($LASTEXITCODE -ne 0) { throw 'Falló la verificación' }
Get-Content .\research\INV-04.2\comparativa.csv
```

El primer comando Python ya lanza un lector independiente. El segundo repite únicamente la lectura y regenera los resúmenes. Para seleccionar la ejecución documentada, añadir 20261215T010214663055Z después de verificar. No usar -O. Se necesitan permisos locales de escritura, ejecución de Python y escucha en loopback. La independencia se comprobó por ejecución directa y revisión de dependencias. No se cerró físicamente el editor durante la prueba.

## Aislamiento, alcance y recomendación

Las siete huellas previas coincidieron con INV-04.1 y se mantuvieron tras las pruebas. Consultar run.antes y despues en [resultados.json](resultados.json). No se ejecutó main.py, no se usó el cliente estable ni se contactó al proveedor. Sin OAuth, consultas reales, instalaciones, cambios globales, publicaciones ni costes de API. No hubo transcripción de respuestas. No se instrumentó la red del sistema operativo.

La implementación exige mantener el simulador, el cliente asíncrono y el verificador, con SQLite y HTTP local. No hubo bloqueos ni fallos inesperados. Una interrupción o aserción fallida puede impedir generar un resumen nuevo, por lo que debe comprobarse el código de salida y el identificador de ejecución. El diseño no prueba concurrencia, reinicios durante transacciones, cambios de datos para una misma clave, autenticación ni esquemas reales.

Recomiendo conservar el banco como prueba de regresión y definir claves de negocio y reglas de actualización antes de una integración autorizada con el proveedor. El resultado se limita a estos fixtures. Véanse [matriz CSV](comparativa.csv) y [fuentes oficiales](fuentes.md).
