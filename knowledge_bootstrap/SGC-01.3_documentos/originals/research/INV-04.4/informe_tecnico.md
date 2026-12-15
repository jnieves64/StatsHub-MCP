# INV-04.4 · Capacidad de extracción bajo restricciones

**Resultado del banco sintético: 20 de 20 pruebas obligatorias aprobadas.** La ejecución [run-1797298216066114700](evidencias/run-1797298216066114700/) incluye 29 escenarios físicos, con dos comprobaciones de compatibilidad adicionales y repeticiones. Se simularon además veinte ventanas por eventos discretos. La aplicación de análisis futuro, su duración y cualquier rendimiento comercial quedan fuera de esta validación.

## Inventario y aislamiento

Se compararon 1.062 archivos antes y después, incluidos los siete de la versión estable y todas las investigaciones previas. Los hashes coinciden con el manifiesto independiente de PowerShell. Solo se escribieron archivos bajo INV-04.4. Se utilizó el intérprete .venv con -B, servicios de prueba en loopback y las bibliotecas instaladas. No se ejecutó main.py. La regresión copia ese archivo exclusivamente para verificar su huella. No hubo contactos con StatsHub, autenticación, modelos, API de pago, instalaciones ni cambios globales. El alcance de esta afirmación es el código ejecutado, sin captura de tráfico del sistema operativo.

## Diseño de evaluación

El [protocolo de criterios](fixtures/criterios.json) se definió antes de medir. Cada plan concreto se guardó antes de enviarlo. Las métricas comunes y referencias están en la [matriz de pruebas](matriz_pruebas.csv) y la [matriz de rendimiento](matriz_rendimiento.csv). El lector verifica SQLite en otro proceso, las claves, la correspondencia con el registro del servidor, los argumentos, UUID, huellas, versiones y resultados preparados. Se registra estado incompleto si falta cualquier trabajo. El lector valida por separado las condiciones de éxito del experimento, que pueden requerir trabajos pendientes o inciertos.

Se compararon dos repeticiones de las modalidades de sesión a carga fija de 30 y dos repeticiones por nivel de concurrencia a 60. Estas repeticiones usan semillas 44 y 45 y latencias constantes. Las cargas de 120 y 300 cambian tamaños y distribución con semilla 44. No son una comparación causal de concurrencia entre sí. Los demás escenarios aíslan restricciones específicas. No se hizo un producto cartesiano ni se ejecutó una hora física.

| Prueba aprobada | Evidencia |
|---|---|
| PT-29 | Una sesión, un catálogo y 30 éxitos por repetición |
| PT-30 | Dos pares de 30 trabajos, 36 frente a 180 peticiones HTTP por repetición |
| PT-31 | Pérdida 404, cinco intentos, dos sesiones y cuatro trabajos completos |
| PT-32 | Dos llamadas para una lectura con 503 y reintento, segundo trabajo local |
| PT-33 | Plazo UTC persistido igual al inicio más presupuesto |
| PT-34 | Dos PID, misma fecha límite, cuatro trabajos sin repetir |
| PT-35 | Un trabajo retenido antes de abrir sesión por falta de tiempo |
| PT-36 | Demora de 3 s, timeout local de hasta 1,1 s, un cargo incierto sin reenvío |
| PT-37 | Dos plazas destinadas a los dos obligatorios |
| PT-38 | Orden 2, 1, 0 y bloqueo de la dependencia inexistente |
| PT-39 | 24 trabajos y estimación por seis grupos, actualizada al gastar cuota |
| PT-40 | 120 latencias con extremos de 120 ms inducidos y tres tamaños |
| PT-41 | Dos envíos y tres pendientes por tiempo, presupuesto y ventana |
| PT-42 | Cuota reducida a tres, reintento tras fecha HTTP y dos trabajos pendientes |
| PT-43 | Seis escenarios, picos medidos de uno, dos y cuatro |
| PT-44 | Ocho resultados fuera de orden correlacionados sin duplicar |
| PT-45 | Tres pares de archivos en cuarentena por JSON corrupto, SHA erróneo y truncamiento |
| PT-46 | ENOSPC inducido dentro de transacción, recuperación local con un solo envío |
| PT-47 | Salida abrupta 77, mismo plazo, dos confirmados y cuatro pendientes |
| PT-48 | 300 trabajos completos en proceso autónomo y cuatro tamaños de ventana simulados |

## Indicadores de referencia

Los 29 escenarios únicos planificaron 978 trabajos. Se completaron 960 contando un acierto local, quedaron 13 pendientes, cinco inciertos y cero fallidos terminales. Hubo 967 envíos de herramienta, tres reintentos, 109 inicializaciones, 109 catálogos, 106 solicitudes DELETE, tres reaperturas tras error y 1.534 operaciones HTTP. La diferencia entre sesiones y DELETE corresponde a dos sesiones del proceso interrumpido y una conexión rota. No se afirma cierre remoto limpio en esos tres casos. Todas las salidas ordinarias verificadas conservaron margen temporal. Los tiempos de PT-47 incluyen un salto de reloj deliberado.

Se recibieron 965 cuerpos con 3.630.342 bytes. Se confirmaron 962 en SQLite y se aislaron tres en PT-45. Las copias testigo verifican los cuerpos originales anteriores al daño. Ninguna de las tres respuestas se aplicó como válida ni se recuperó a partir del testigo. Dos envíos carecieron de cuerpo en el cliente por timeout y conexión rota. Se comprobaron cero pérdidas silenciosas, duplicados de datos vigentes y excesos de cuota o plazo de admisión. PT-30 incluye las referencias de PT-29. Los agregados proceden de los escenarios únicos, no de sumar las filas de pruebas.

| Carga | Modalidad | Simultáneas | Tiempo real por repetición (s) | HTTP por repetición | Trabajos/min¹ |
|---:|---|---:|---|---:|---:|
| 30 | Reutilizable | 1 | 1,240 / 1,134 | 36 | 1.516 |
| 30 | Por intento | 1 | 2,487 / 1,397 | 180 | 927 |
| 60 | Reutilizable | 1 | 4,701 / 4,886 | 66 | 751 |
| 60 | Reutilizable | 2 | 3,333 / 3,456 | 72 | 1.061 |
| 60 | Reutilizable | 4 | 2,626 / 2,608 | 84 | 1.376 |
| 120 | Reutilizable | 2 | 4,610 | 132 | 1.562 |
| 300 | Reutilizable | 4 | 12,403 | 324 | 1.451 |

¹ Tasa calculada sobre tiempos reales agregados por fila. Es una normalización de mediciones cortas, no un minuto sostenido. La reutilización redujo el tráfico HTTP un 80 % en las series de 30. En las de 60, cuatro sesiones dieron unas 1,83 veces el rendimiento de una. El P95 individual aumentó de 51,3–51,9 a 61,0–61,5 ms. El criterio de mayor rendimiento agregado y el de menor latencia individual conducen a elecciones diferentes.

## Distribuciones y costes

| n | Media ms | Mediana | Desv. muestral | P90 | P95 | P99 | Mín. | Máx. |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 120 | 14,62 | 9,99 | 19,87 | 18,93 | 29,35 | 126,23 | 5,18 | 127,38 |
| 300 | 18,39 | 15,00 | 17,77 | 23,19 | 31,36 | 129,24 | 7,47 | 130,41 |

Se ordena la muestra y se toma el rango superior entero de n por la fracción del percentil, indexado desde uno. Se omiten P90, P95 y P99 con menos de 10, 20 y 100 observaciones respectivamente. Los valores de cola con una o pocas observaciones son descriptivos. Se mide desde la entrada a call_tool hasta el modelo o error, incluida captura, sin arranque ni confirmación posterior. Se conservan estadísticas por grupo en audit.json.

En PT-48 el motor consumió 11,113 s de los 12,403 s del escenario. Se acumularon 6,922 s de captura y persistencia. Este contador no incluye todas las operaciones de planificación y de libro de consumo. Las duraciones acumuladas de trabajadores concurrentes se solapan y no deben sumarse para deducir el tiempo de pared. En una medición adicional de 30 llamadas, la espera inducida media fue 5,257 ms dentro de 7,700 ms de HTTP. El tramo exterior de SDK y programación asíncrona, descontando captura y HTTP, fue 0,989 ms. La persistencia media fue 20,774 ms. No se aisló tiempo de CPU exclusivo del SDK. Véase [perfil](evidencias/run-1797298216066114700/profile/breakdown.json).

## Capacidad virtual dentro de 60 minutos

| Extracción min | Rango completado | Mediana | Conservadora | Obligatorios medios | Reserva posterior min |
|---:|---:|---:|---:|---:|---:|
| 15 | 71–78 | 76 | 29 | 35,81 % | 45 |
| 30 | 151–159 | 153 | 60 | 73,33 % | 30 |
| 45 | 231–240 | 237 | 92 | 100 % | 15 |
| 55 | 240–240 | 240 | 112 | 100 % | 5 |

Son simulaciones separadas del banco físico, con duraciones en segundos y supuestos documentados en [política temporal](politica_temporal.md). El total de 300 no cabe en el presupuesto de 240. En 15 y 30 minutos limita el tiempo, en 45 intervienen tiempo y cuota y en 55 domina la cuota. La estimación conservadora aplica un peor P95 con margen a todos los trabajos y por ello queda por debajo de las trayectorias realizadas. No es una cota garantizada. Los 210 obligatorios se completaron en las cinco semillas de 45 y 55 minutos. No se midió si el análisis posterior cabe en las reservas. [Matriz de capacidad](capacidad_operativa.csv) y [detalle virtual](evidencias/run-1797298216066114700/virtual.csv).

## Resiliencia y regresión

El motor nuevo confirmó versiones 1 y 2 ante tres respuestas con una repetida en el escenario 49. En el 50 conservó la incertidumbre de una desconexión. PT-47 combinó dos sesiones, corte real y proximidad virtual al plazo. El hijo de recuperación no emitió nuevas solicitudes. Una ventana explícitamente distinta procesó solo los identificadores 2 a 5, sin arrastrar el incierto de PT-36. [Prueba de traspaso](evidencias/run-1797298216066114700/next-window/proof.json). Las mediciones adicionales de perfil y traspaso se excluyen de los 29 escenarios.

La regresión independiente en copia aislada completó 16 pruebas y dos adicionales de INV-04.3 y 12 de INV-04.2, con 41 de 41 coincidencias de modelo normalizado y cuerpo en el banco anterior. Las carpetas de desarrollo previas a la referencia incluyen pruebas interrumpidas. Se corrigieron la creación del directorio de regresión, la ausencia de cabecera de cuota en timeout y la cancelación del trabajador por desconexión. Solo se evalúa la ejecución completa indicada al inicio.

## Reproducción local

Desde PowerShell, con el entorno ya instalado y los archivos anteriores presentes, ejecutar en orden.

```powershell
Set-Location 'C:\Users\pc\StatsHub-MCP'
.\.venv\Scripts\python.exe -B .\research\INV-04.4\tests\regression.py
if ($LASTEXITCODE -ne 0) { throw 'Regresión fallida' }
.\.venv\Scripts\python.exe -B .\research\INV-04.4\tests\run.py
if ($LASTEXITCODE -ne 0) { throw 'Batería fallida' }
Import-Csv .\research\INV-04.4\matriz_pruebas.csv | Format-Table prueba,estado,enviadas,completadas,pendientes,inciertas
Import-Csv .\research\INV-04.4\capacidad_operativa.csv | Format-Table
```

El primer comando Python crea copias fechadas. El segundo ejecuta matriz, traspaso, perfil y auditoría en procesos locales. Los resúmenes superiores reflejan la última ejecución correcta. Cada carpeta conserva su copia. No activar -O. Se requieren permisos de loopback y escritura local. Las latencias varían con el equipo. Para volver a auditar la ejecución documentada usar:

```powershell
.\.venv\Scripts\python.exe -B .\research\INV-04.4\tests\report.py .\research\INV-04.4\evidencias\run-1797298216066114700
```

## Límites y recomendación

La aprobación corresponde a las condiciones ensayadas. No se probaron límites comerciales, caídas del sistema operativo, carga sostenida de una hora, análisis estadístico real, credenciales ni un plazo duro bajo bloqueo de disco o red. La cola por tandas espera al más lento. Dos repeticiones no bastan para elegir concurrencia definitiva. El cierre abrupto no puede producir un DELETE garantizado. Se recomienda evaluar con más repeticiones un analizador sintético concurrente con la persistencia y una cuota acumulada entre ventanas antes de fijar el reparto temporal. Véanse [arquitectura](arquitectura.md), [esquema](esquema.sql), [fuentes](fuentes.md) y [resultados](resultados.json).
