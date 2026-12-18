# MET-01.2-EXP-01 · Informe técnico

## Resumen
Se registraron 64 contratos iniciales. De 205 comparaciones distintas, 205 coinciden con la expectativa. Las réplicas no duplican el recuento. Recomiendo aprobar el alcance sintético sujeto a revisión del usuario.

## Entorno y arquitectura
Windows 11, AMD64. Python 3.15.3 (tags/v3.15.3:3c3c05e, Dec  8 2026, 12:38:11) [MSC v.1952 64 bit (AMD64)]. Se autorizó crear `C:\Users\jnieves4\StatsHub-MCP\methodology\MET-01.2\.venv` sin pip al faltar el entorno anterior y la ruta de pc. Solo biblioteca estándar. El lanzador inicia dos intérpretes aislados sin escritura de bytecode. El gancho de auditoría de los procesos experimentales rechaza sockets, procesos auxiliares y comandos del sistema. CA-E11 se basa en inspección de acciones y código. No se instalaron paquetes ni se ejecutó el cliente MCP. No hubo consultas externas, autenticación, commits ni cambios globales.

registro.py construye las definiciones y motor.py implementa las operaciones. fixtures.py y los casos literales en pruebas.py fijan las entradas y oráculos. Los resultados agrupados se leen como numerador, denominador y valor. Las medias conservan los totales y los pares de entrada. Las fracciones se serializan en forma reducida. matriz_pruebas.csv y resultados.json comparan esperado y obtenido por subcaso. matriz_trazabilidad.csv distingue reglas del contrato de las evaluadas en cada caso. PASS puede corresponder al rechazo esperado de un dato inválido.

## Pruebas y controles
| Grupo | Estado | Coincidencias |
|---|---|---|
| PT-M01 | PASS | 11/11 |
| PT-M02 | PASS | 11/11 |
| PT-M03 | PASS | 3/3 |
| PT-M04 | PASS | 4/4 |
| PT-M05 | PASS | 6/6 |
| PT-M06 | PASS | 6/6 |
| PT-M07 | PASS | 2/2 |
| PT-M08 | PASS | 2/2 |
| PT-M09 | PASS | 2/2 |
| PT-M10 | PASS | 2/2 |
| PT-M11 | PASS | 3/3 |
| PT-M12 | PASS | 2/2 |
| PT-M13 | PASS | 1/1 |
| PT-M14 | PASS | 2/2 |
| PT-M15 | PASS | 7/7 |
| PT-M16 | PASS | 1/1 |
| PT-M17 | PASS | 2/2 |
| PT-M18 | PASS | 38/38 |
| PT-M19 | PASS | 76/76 |
| PT-M20 | PASS | 3/3 |
| EX-M01 | PASS | 8/8 |
| EX-M02 | PASS | 2/2 |
| EX-M03 | PASS | 2/2 |
| EX-M04 | PASS | 3/3 |
| EX-M05 | PASS | 1/1 |
| EX-M06 | PASS | 5/5 |

## Criterios
| ID | Estado | Evidencia |
|---|---|---|
| CA-E01 | PASS | 20 principales |
| CA-E02 | PASS | 6 complementarios |
| CA-E03 | PASS | Revisión del guion §§12–13 y matriz por caso |
| CA-E04 | PASS | PT-M19 y catálogo |
| CA-E05 | PASS | principios_matematicos.csv |
| CA-E06 | PASS | PT-M18 y reglas_integridad.csv |
| CA-E07 | PASS | PT-M04, M05 y EX-M03 |
| CA-E08 | PASS | PT-M17, contenido y huella |
| CA-E09 | PASS | Comparaciones exactas |
| CA-E10 | PASS | PT-M20 y A/B |
| CA-E11 | PASS | Revisión manual de código y comandos locales, sin telemetría de red |
| CA-E12 | PASS | antes.csv y despues.csv |
| CA-E13 | PASS | EX-M06 |
| CA-E14 | PASS | Inventario y verificador |

## Reproducción y mutaciones
PID 15308 y 4660. Los metadatos volátiles se guardan en A/meta.json y B/meta.json. El contenido canónico usa JSON UTF-8 ordenado sin espacios.
- A `548b0665208369f3ff830241a4df9779fde011f4e16afb78ac28e1c34b64177d`
- B `548b0665208369f3ff830241a4df9779fde011f4e16afb78ac28e1c34b64177d`

Cada mutante se ejecutó en un módulo transitorio con control de referencia.
- ausente · PASS · valor mutado ZERO
- media · PASS · valor mutado 4/5
- prórroga · PASS · valor mutado [48, 95, 95]
- original · PASS · valor mutado False
- negativo · PASS · valor mutado True

## Protección y limitaciones
6973 archivos iniciales, 6973 finales, 0 diferencias de ruta o SHA-256. Los inventarios incluyen .git y excluyen exclusivamente el árbol experimental nuevo. manifest.json cubre los entregables salvo el entorno y el propio manifiesto.

Los resultados solo cubren los fixtures. No acreditan validez empírica, capacidad predictiva, preparación para producción, disponibilidad de datos ni equivalencia con Betano Colombia, StatsHub u Opta. La elegibilidad real y las fórmulas de posesión y atajadas quedan pendientes. La reconstrucción temporal supone mitades certificadas completas. La prueba de relevos presupone cobertura declarada y no infiere vínculos ausentes. La aprobación definitiva corresponde al usuario.

## Repetición y verificación independiente en PowerShell
La repetición comprueba la línea base y reemplaza las evidencias generadas. El segundo comando de Python permite verificar sin regenerar.

```powershell
Set-Location -LiteralPath 'C:\Users\jnieves4\StatsHub-MCP\methodology\MET-01.2'
& .\.venv\Scripts\python.exe -I -B repetir.py
& .\.venv\Scripts\python.exe -I -B aislado.py verificar.py
```

## Rutas
- `C:\Users\jnieves4\StatsHub-MCP\methodology\MET-01.2\A\contenido.json`
- `C:\Users\jnieves4\StatsHub-MCP\methodology\MET-01.2\A\estados.json`
- `C:\Users\jnieves4\StatsHub-MCP\methodology\MET-01.2\A\meta.json`
- `C:\Users\jnieves4\StatsHub-MCP\methodology\MET-01.2\aislado.py`
- `C:\Users\jnieves4\StatsHub-MCP\methodology\MET-01.2\antes.csv`
- `C:\Users\jnieves4\StatsHub-MCP\methodology\MET-01.2\B\contenido.json`
- `C:\Users\jnieves4\StatsHub-MCP\methodology\MET-01.2\B\estados.json`
- `C:\Users\jnieves4\StatsHub-MCP\methodology\MET-01.2\B\meta.json`
- `C:\Users\jnieves4\StatsHub-MCP\methodology\MET-01.2\catalogo_variables.csv`
- `C:\Users\jnieves4\StatsHub-MCP\methodology\MET-01.2\catalogo_variables.json`
- `C:\Users\jnieves4\StatsHub-MCP\methodology\MET-01.2\criterios_aceptacion.md`
- `C:\Users\jnieves4\StatsHub-MCP\methodology\MET-01.2\despues.csv`
- `C:\Users\jnieves4\StatsHub-MCP\methodology\MET-01.2\fixtures.py`
- `C:\Users\jnieves4\StatsHub-MCP\methodology\MET-01.2\fuentes.md`
- `C:\Users\jnieves4\StatsHub-MCP\methodology\MET-01.2\fundamento_teorico.md`
- `C:\Users\jnieves4\StatsHub-MCP\methodology\MET-01.2\informe.py`
- `C:\Users\jnieves4\StatsHub-MCP\methodology\MET-01.2\matriz_pruebas.csv`
- `C:\Users\jnieves4\StatsHub-MCP\methodology\MET-01.2\matriz_trazabilidad.csv`
- `C:\Users\jnieves4\StatsHub-MCP\methodology\MET-01.2\metricas_derivadas.json`
- `C:\Users\jnieves4\StatsHub-MCP\methodology\MET-01.2\motor.py`
- `C:\Users\jnieves4\StatsHub-MCP\methodology\MET-01.2\nombres.txt`
- `C:\Users\jnieves4\StatsHub-MCP\methodology\MET-01.2\principios_matematicos.csv`
- `C:\Users\jnieves4\StatsHub-MCP\methodology\MET-01.2\protocolo.md`
- `C:\Users\jnieves4\StatsHub-MCP\methodology\MET-01.2\pruebas.py`
- `C:\Users\jnieves4\StatsHub-MCP\methodology\MET-01.2\registro.py`
- `C:\Users\jnieves4\StatsHub-MCP\methodology\MET-01.2\reglas_integridad.csv`
- `C:\Users\jnieves4\StatsHub-MCP\methodology\MET-01.2\repetir.py`
- `C:\Users\jnieves4\StatsHub-MCP\methodology\MET-01.2\resultados.json`
- `C:\Users\jnieves4\StatsHub-MCP\methodology\MET-01.2\revision_local.json`
- `C:\Users\jnieves4\StatsHub-MCP\methodology\MET-01.2\verificar.py`
- `C:\Users\jnieves4\StatsHub-MCP\methodology\MET-01.2\informe_tecnico.md`
- `C:\Users\jnieves4\StatsHub-MCP\methodology\MET-01.2\manifest.json`
