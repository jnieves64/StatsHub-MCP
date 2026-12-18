# MET-01.3-EXP-02 v1.0.0 · Informe técnico

## Dictamen
Se planificaron 187 subcasos, se ejecutaron 187 y se aprobaron 187. Se cumplieron 20 de 20 criterios. Recomiendo aprobación del alcance sintético probado para revisión independiente D2. La decisión y el eventual cierre N3 pertenecen a MET-01.3-D2.

## Entorno y arquitectura
Windows 11 AMD64, Python 3.15.3 (tags/v3.15.3:3c3c05e, Dec  8 2026, 12:38:11) [MSC v.1952 64 bit (AMD64)]. Intérprete local autorizado `C:\Users\jnieves4\StatsHub-MCP\methodology\MET-01.2\.venv\Scripts\python.exe`. Solo biblioteca estándar. Se copiaron literalmente el núcleo estadístico de EXP-01, su lanzador, sus enunciados PD y el registro de variables de MET-01.2. La capa nueva contiene marco.py, series.py, operaciones.py, catalogo.py y perfiles.py. El núcleo histórico se mantiene intacto. Las correcciones temporales están en la ruta de ejecución nueva.

## Inventario y perfiles
Se reconciliaron 72 elementos descriptivos y 10 diagnósticos, en total 82. Los 42 procedimientos de EXP-01 agrupaban variantes y no eran el inventario conceptual. El recuento de 76 se descartó por instrucción metodológica. La distribución por correspondencia es {'GROUPED': 43, 'DIRECT': 22, 'DERIVED': 17}. La muestra completa FD-01 produce 82 resultados válidos. El ejercicio prueba una configuración sintética. La aplicabilidad efectiva de cada contrato depende de sus datos y parámetros.

CORE selecciona 27 elementos. FULL solicita 82. CUSTOM incorpora el marco y las dependencias de la selección. El perfil explicita solicitudes omitidas y distingue estados de ejecución y diagnóstico. Se calculan 4608 relaciones descriptivas y 640 diagnósticas, más 1152 relaciones de variantes que no aumentan el inventario. El marco puede ser identificado, cuantitativo o desconocido. Se contrastan las cinco coberturas de referencia y los conjuntos anidados. Véanse notas.md y los contratos para fórmulas, denominadores, ejes, condiciones y límites.

## Hallazgos
Los antecedentes y la aprobación N3 previa son información comunicada por dirección. Los contrastes locales figuran en matriz_resolucion_hallazgos.csv. Ninguna mitigación cierra definitivamente el hallazgo de origen.

|ID|Tratamiento local|Pruebas|Situación|
|---|---|---|---|
|HA-07|Validación previa contra el registro|PT-D54|Abierto en MET-01.2 con mitigación local|
|HA-08|Validación por siete dominios|PT-D54 PT-D56|Abierto en MET-01.2 con mitigación local|
|HA-09|Clave de encuentro y contexto homogéneo|PT-D54|Abierto en MET-01.2 con mitigación local|
|HA-10|Intensidad conjunta UNVERIFIED sin descartar registros|PT-D38|Abierto para MET-01.5|
|HA-11|82 salidas reconciliadas|PT-D31 PT-D32 PT-D48|Revisión D2 pendiente|
|HA-12|Validación de k desde cero|PT-D44|Revisión D2 pendiente|
|HA-13|Reglas propias de pendiente ventanas y autocorrelación|PT-D45 PT-D46 EX-D11|Revisión D2 pendiente|
|HA-14|Selección CORE FULL CUSTOM y diez diagnósticos|PT-D47 PT-D48 PT-D49 PT-D50 PT-D57 PT-D58 PT-D59 EX-D10|Revisión D2 pendiente|
|HA-15|Constructor real y recuento de estados|EX-D15|Revisión D2 pendiente|
|HA-16|Marco explícito y denominadores separados|PT-D51 PT-D52 PT-D53 PT-D54|Revisión D2 pendiente|
|HA-17|Matrices descriptiva diagnóstica y técnica|PT-D55 PT-D56|Revisión D2 pendiente|

## Pruebas y controles
Las réplicas no duplican subcasos. Los 260 y 205 casos de regresión se cuentan internamente en sus controles. Las matrices detallan expectativas, resultados y alcance de trazabilidad por familia.

|Grupo|Previstos|Ejecutados|Aprobados|Estado|
|---|---|---|---|---|
|PT-D31|3|3|3|PASS|
|PT-D32|3|3|3|PASS|
|PT-D33|3|3|3|PASS|
|PT-D34|2|2|2|PASS|
|PT-D35|3|3|3|PASS|
|PT-D36|4|4|4|PASS|
|PT-D37|3|3|3|PASS|
|PT-D38|4|4|4|PASS|
|PT-D39|3|3|3|PASS|
|PT-D40|5|5|5|PASS|
|PT-D41|2|2|2|PASS|
|PT-D42|3|3|3|PASS|
|PT-D43|5|5|5|PASS|
|PT-D44|7|7|7|PASS|
|PT-D45|6|6|6|PASS|
|PT-D46|5|5|5|PASS|
|PT-D47|3|3|3|PASS|
|PT-D48|4|4|4|PASS|
|PT-D49|5|5|5|PASS|
|PT-D50|9|9|9|PASS|
|PT-D51|4|4|4|PASS|
|PT-D52|3|3|3|PASS|
|PT-D53|2|2|2|PASS|
|PT-D54|11|11|11|PASS|
|PT-D55|8|8|8|PASS|
|PT-D56|10|10|10|PASS|
|PT-D57|3|3|3|PASS|
|PT-D58|4|4|4|PASS|
|PT-D59|2|2|2|PASS|
|PT-D60|2|2|2|PASS|
|EX-D09|2|2|2|PASS|
|EX-D10|3|3|3|PASS|
|EX-D11|3|3|3|PASS|
|EX-D12|10|10|10|PASS|
|EX-D13|5|5|5|PASS|
|EX-D14|3|3|3|PASS|
|EX-D15|27|27|27|PASS|
|EX-D16|3|3|3|PASS|

## Mutaciones y regresiones
mutaciones.json conserva control, cambio, resultado alterado y detector. Los identificadores 1 a 10 corresponden a EXP-01. Las mutaciones nuevas utilizan módulos transitorios.

|ID|Grupo|Detector|Detectada|
|---|---|---|---|
|1|PT-D02|seis estados|True|
|2|PT-D09|[0, 1, 1, 2, 3, 5]|True|
|3|PT-D05|modes1|True|
|4|PT-D04|P50|True|
|5|PT-D20|2|True|
|6|PT-D21|FD06|True|
|7|PT-D22|avg|True|
|8|PT-D27|original|True|
|9|PT-D28|duplicado|True|
|10|PT-D28|desconocida|True|
|MUT-D11|PT-D31|incompleto|True|
|MUT-D12|PT-D44|cero|True|
|MUT-D13|PT-D45|irregular B|True|
|MUT-D14|PT-D48|completo|True|
|MUT-D15|PT-D52|FC02|True|
|MUT-D16|PT-D55|dispersión proporción|True|
|MUT-D17|PT-D37|sin unión|True|
|MUT-D18|PT-D41|acumulada|True|
|MUT-D19|PT-D40|bordes|True|
|MUT-D20|EX-D15|integral|True|

EXP-01 ejecutó 260 casos, dos procesos, mutantes y sus doce mediciones históricas. Hashes ['9b5c2747592417eb5132b116a4b9cf1a23b85ec5c53b50c4b890cd1ee85c1b87', '9b5c2747592417eb5132b116a4b9cf1a23b85ec5c53b50c4b890cd1ee85c1b87']. MET-01.2 ejecutó 205 casos y obtuvo ['548b0665208369f3ff830241a4df9779fde011f4e16afb78ac28e1c34b64177d', '548b0665208369f3ff830241a4df9779fde011f4e16afb78ac28e1c34b64177d']. El resultado de identidad de componentes reutilizados fue True. Se contrastaron las fórmulas compartidas en PT-D50 y los perfiles en EX-D10. diferencias_versiones.csv delimita cambios autorizados. No se detectaron diferencias no autorizadas en esos contrastes. No se exige coincidencia global entre versiones.

## Reproducibilidad
Los procesos [25556, 4936] generaron A.json y B.json con SHA-256 ['52e12915db7189d57d55b60d3dd329a67689af5f880d5cd0f7be9e429283c161', '52e12915db7189d57d55b60d3dd329a67689af5f880d5cd0f7be9e429283c161']. El contenido incluye casos deterministas, perfiles y mutantes. Los tiempos y PID se conservan aparte. Las referencias aprobadas de FD-01 y FD-02 se mantuvieron. El oráculo confirma 21 contrastes independientes.

## Rendimiento
Las 24 filas nuevas representan 45600 perfiles y 3762000 observaciones. La primera repetición de cada configuración mide el pico tracemalloc completo. Las otras miden el pico del primer perfil. Se controla el conjunto de salidas válidas por perfil. El CSV desglosa tiempos, semillas, rendimiento, listas de procedimientos y hashes. El ensayo anterior se conserva por separado.

|Escenario|Perfiles|n|Ejecutados por perfil|No pedidos|Segundos|Pico bytes|Salida bytes|
|---|---|---|---|---|---|---|---|
|RC-F01.CORE.1|100|20|27|55|0.14676050003618002|166100|1678159|
|RC-F01.CORE.2|100|20|27|55|0.047355799993965775|133970|1678620|
|RC-F01.CORE.3|100|20|27|55|0.047229700023308396|132869|1678179|
|RC-F01.FULL.1|100|20|82|0|0.434373099997174|232932|2003468|
|RC-F01.FULL.2|100|20|82|0|0.1427403999841772|190748|2004043|
|RC-F01.FULL.3|100|20|82|0|0.14075729995965958|189351|2003438|
|RC-F02.CORE.1|500|50|27|55|1.1014397999970242|202521|8788604|
|RC-F02.CORE.2|500|50|27|55|0.3795144999749027|153326|8788483|
|RC-F02.CORE.3|500|50|27|55|0.3785652000224218|153286|8789060|
|RC-F02.FULL.1|500|50|82|0|7.232357700006105|323649|12373963|
|RC-F02.FULL.2|500|50|82|0|1.3602633999544196|253460|12373153|
|RC-F02.FULL.3|500|50|82|0|1.3961316999630071|252233|12374822|
|RC-F03.CORE.1|2000|50|27|55|7.1357146999798715|203082|35268759|
|RC-F03.CORE.2|2000|50|27|55|1.5761395000154153|153346|35269752|
|RC-F03.CORE.3|2000|50|27|55|1.5522268999484368|153331|35269530|
|RC-F03.FULL.1|2000|50|82|0|36.86709970002994|324498|49623147|
|RC-F03.FULL.2|2000|50|82|0|10.211979600018822|252702|49626596|
|RC-F03.FULL.3|2000|50|82|0|9.245568300015293|252781|49621261|
|RC-F04.CORE.1|5000|100|27|55|34.871634599985555|263744|94252016|
|RC-F04.CORE.2|5000|100|27|55|12.828291299985722|186408|94251699|
|RC-F04.CORE.3|5000|100|27|55|12.535335700027645|186373|94252142|
|RC-F04.FULL.1|5000|100|82|0|91.42902720003622|471167|161949575|
|RC-F04.FULL.2|5000|100|82|0|35.70049459999427|361449|161947078|
|RC-F04.FULL.3|5000|100|82|0|30.99180920002982|362410|161956512|

## Criterios
|Criterio|Estado|Base|
|---|---|---|
|CA-D17|PASS|PT-D31 y D32|
|CA-D18|PASS|Catálogo y PT-D48|
|CA-D19|PASS|PT-D31 a D60|
|CA-D20|PASS|EX-D09 a D16|
|CA-D21|PASS|EX-D09|
|CA-D22|PASS|PT-D44|
|CA-D23|PASS|PT-D45 y D46|
|CA-D24|PASS|PT-D47 a D49|
|CA-D25|PASS|PT-D50 y EX-D10|
|CA-D26|PASS|PT-D51 a D54|
|CA-D27|PASS|PT-D55 y D56|
|CA-D28|PASS|EX-D12|
|CA-D29|PASS|EX-D13 mutantes|
|CA-D30|PASS|EX-D13|
|CA-D31|PASS|EX-D14|
|CA-D32|PASS|EX-D15|
|CA-D33|PASS|PT-D60|
|CA-D34|PASS|EX-D16 inventarios|
|CA-D35|PASS|Inspección local y revisión de código|
|CA-D36|PASS|Manifiesto, matrices y verificación separada|

## Integridad e incidencias
Se registraron 40 archivos antes y 40 después, con igualdad de inventarios True. La carpeta tmpva8h63pl de EXP-01 devolvió acceso denegado dentro del entorno restringido. Dos listados de solo lectura con permiso adicional comprobaron que estaba vacía. La revisión de comandos y código, el aislamiento -I -B y el gancho de auditoría sustentan CA-D35. No se utilizó telemetría de red. No hubo consultas, instalaciones, autenticaciones, datos reales, cambios globales ni commits.

El primer intento del oráculo necesitó convertir la varianza de referencia a fracción para calcular r0. No cambió la expectativa. En la primera pasada PT-D58 detectó etiquetas de grupo predeterminadas al crear observaciones sin contexto. Se conservan preliminar.json y su metadato. La asignación se trasladó al fixture con agrupación explícita. La medición ya iniciada utilizó exactamente las etiquetas alternas previstas en ese fixture. El constructor estadístico y los parámetros de carga se mantuvieron. El contraste de plantillas comprobó las doce semillas. Al comparar los perfiles preliminares con los finales, FD-06 también perdió la clasificación de heterogeneidad sin evidencia y pasó a UNVERIFIED. Los demás diagnósticos y procedimientos de FD-06 se conservaron. Véase contraste_generador.json. La corrección no se extrapola a muestras reales.

No se evaluaron validez empírica, capacidad predictiva, suficiencia real, homologación con StatsHub, equivalencia comercial, preparación productiva ni cumplimiento integral de 60 minutos. Las salidas sintéticas no son recomendaciones.

## Repetición y verificación
Desde el repositorio original. La repetición crea un espacio aislado dentro del experimento y conserva la evidencia base. La carpeta restringida requiere la comprobación separada descrita en protocolo.md.

```powershell
Set-Location -LiteralPath 'C:\Users\jnieves4\StatsHub-MCP\methodology\MET-01.5\continuacion\_reg\methodology\MET-01.3-EXP-02'
& 'C:\Users\jnieves4\StatsHub-MCP\methodology\MET-01.2\.venv\Scripts\python.exe' -I -B local.py verificar.py
& 'C:\Users\jnieves4\StatsHub-MCP\methodology\MET-01.2\.venv\Scripts\python.exe' -I -B local.py repetir.py
```

## Entregables
- `C:\Users\jnieves4\StatsHub-MCP\methodology\MET-01.5\continuacion\_reg\methodology\MET-01.3-EXP-02\A.json`
- `C:\Users\jnieves4\StatsHub-MCP\methodology\MET-01.5\continuacion\_reg\methodology\MET-01.3-EXP-02\A_meta.json`
- `C:\Users\jnieves4\StatsHub-MCP\methodology\MET-01.5\continuacion\_reg\methodology\MET-01.3-EXP-02\B.json`
- `C:\Users\jnieves4\StatsHub-MCP\methodology\MET-01.5\continuacion\_reg\methodology\MET-01.3-EXP-02\B_meta.json`
- `C:\Users\jnieves4\StatsHub-MCP\methodology\MET-01.5\continuacion\_reg\methodology\MET-01.3-EXP-02\antes.json`
- `C:\Users\jnieves4\StatsHub-MCP\methodology\MET-01.5\continuacion\_reg\methodology\MET-01.3-EXP-02\auditoria_algebraica.json`
- `C:\Users\jnieves4\StatsHub-MCP\methodology\MET-01.5\continuacion\_reg\methodology\MET-01.3-EXP-02\carpeta_restringida.json`
- `C:\Users\jnieves4\StatsHub-MCP\methodology\MET-01.5\continuacion\_reg\methodology\MET-01.3-EXP-02\catalogo.py`
- `C:\Users\jnieves4\StatsHub-MCP\methodology\MET-01.5\continuacion\_reg\methodology\MET-01.3-EXP-02\catalogo_procedimientos.csv`
- `C:\Users\jnieves4\StatsHub-MCP\methodology\MET-01.5\continuacion\_reg\methodology\MET-01.3-EXP-02\catalogo_procedimientos.json`
- `C:\Users\jnieves4\StatsHub-MCP\methodology\MET-01.5\continuacion\_reg\methodology\MET-01.3-EXP-02\cerrar.py`
- `C:\Users\jnieves4\StatsHub-MCP\methodology\MET-01.5\continuacion\_reg\methodology\MET-01.3-EXP-02\contraste.py`
- `C:\Users\jnieves4\StatsHub-MCP\methodology\MET-01.5\continuacion\_reg\methodology\MET-01.3-EXP-02\contrato_cobertura.json`
- `C:\Users\jnieves4\StatsHub-MCP\methodology\MET-01.5\continuacion\_reg\methodology\MET-01.3-EXP-02\contratos_perfiles.json`
- `C:\Users\jnieves4\StatsHub-MCP\methodology\MET-01.5\continuacion\_reg\methodology\MET-01.3-EXP-02\criterios_aceptacion.md`
- `C:\Users\jnieves4\StatsHub-MCP\methodology\MET-01.5\continuacion\_reg\methodology\MET-01.3-EXP-02\despues.json`
- `C:\Users\jnieves4\StatsHub-MCP\methodology\MET-01.5\continuacion\_reg\methodology\MET-01.3-EXP-02\documentar.py`
- `C:\Users\jnieves4\StatsHub-MCP\methodology\MET-01.5\continuacion\_reg\methodology\MET-01.3-EXP-02\fixtures.json`
- `C:\Users\jnieves4\StatsHub-MCP\methodology\MET-01.5\continuacion\_reg\methodology\MET-01.3-EXP-02\hallazgos.csv`
- `C:\Users\jnieves4\StatsHub-MCP\methodology\MET-01.5\continuacion\_reg\methodology\MET-01.3-EXP-02\inventario_conceptual.json`
- `C:\Users\jnieves4\StatsHub-MCP\methodology\MET-01.5\continuacion\_reg\methodology\MET-01.3-EXP-02\local.py`
- `C:\Users\jnieves4\StatsHub-MCP\methodology\MET-01.5\continuacion\_reg\methodology\MET-01.3-EXP-02\marco.py`
- `C:\Users\jnieves4\StatsHub-MCP\methodology\MET-01.5\continuacion\_reg\methodology\MET-01.3-EXP-02\matriz_aplicabilidad_descriptiva.csv`
- `C:\Users\jnieves4\StatsHub-MCP\methodology\MET-01.5\continuacion\_reg\methodology\MET-01.3-EXP-02\matriz_aplicabilidad_diagnostica.csv`
- `C:\Users\jnieves4\StatsHub-MCP\methodology\MET-01.5\continuacion\_reg\methodology\MET-01.3-EXP-02\matriz_aplicabilidad_tecnica.csv`
- `C:\Users\jnieves4\StatsHub-MCP\methodology\MET-01.5\continuacion\_reg\methodology\MET-01.3-EXP-02\matriz_correspondencia.csv`
- `C:\Users\jnieves4\StatsHub-MCP\methodology\MET-01.5\continuacion\_reg\methodology\MET-01.3-EXP-02\matriz_pruebas.csv`
- `C:\Users\jnieves4\StatsHub-MCP\methodology\MET-01.5\continuacion\_reg\methodology\MET-01.3-EXP-02\matriz_resolucion_hallazgos.csv`
- `C:\Users\jnieves4\StatsHub-MCP\methodology\MET-01.5\continuacion\_reg\methodology\MET-01.3-EXP-02\matriz_trazabilidad.csv`
- `C:\Users\jnieves4\StatsHub-MCP\methodology\MET-01.5\continuacion\_reg\methodology\MET-01.3-EXP-02\medir.py`
- `C:\Users\jnieves4\StatsHub-MCP\methodology\MET-01.5\continuacion\_reg\methodology\MET-01.3-EXP-02\mutaciones.json`
- `C:\Users\jnieves4\StatsHub-MCP\methodology\MET-01.5\continuacion\_reg\methodology\MET-01.3-EXP-02\nucleo.py`
- `C:\Users\jnieves4\StatsHub-MCP\methodology\MET-01.5\continuacion\_reg\methodology\MET-01.3-EXP-02\operaciones.py`
- `C:\Users\jnieves4\StatsHub-MCP\methodology\MET-01.5\continuacion\_reg\methodology\MET-01.3-EXP-02\oraculo.py`
- `C:\Users\jnieves4\StatsHub-MCP\methodology\MET-01.5\continuacion\_reg\methodology\MET-01.3-EXP-02\paquete.py`
- `C:\Users\jnieves4\StatsHub-MCP\methodology\MET-01.5\continuacion\_reg\methodology\MET-01.3-EXP-02\perfiles.py`
- `C:\Users\jnieves4\StatsHub-MCP\methodology\MET-01.5\continuacion\_reg\methodology\MET-01.3-EXP-02\plan.py`
- `C:\Users\jnieves4\StatsHub-MCP\methodology\MET-01.5\continuacion\_reg\methodology\MET-01.3-EXP-02\plan_congelado.json`
- `C:\Users\jnieves4\StatsHub-MCP\methodology\MET-01.5\continuacion\_reg\methodology\MET-01.3-EXP-02\principios_descriptivos.csv`
- `C:\Users\jnieves4\StatsHub-MCP\methodology\MET-01.5\continuacion\_reg\methodology\MET-01.3-EXP-02\principios_originales.csv`
- `C:\Users\jnieves4\StatsHub-MCP\methodology\MET-01.5\continuacion\_reg\methodology\MET-01.3-EXP-02\protocolo.md`
- `C:\Users\jnieves4\StatsHub-MCP\methodology\MET-01.5\continuacion\_reg\methodology\MET-01.3-EXP-02\pruebas.py`
- `C:\Users\jnieves4\StatsHub-MCP\methodology\MET-01.5\continuacion\_reg\methodology\MET-01.3-EXP-02\rc0.json`
- `C:\Users\jnieves4\StatsHub-MCP\methodology\MET-01.5\continuacion\_reg\methodology\MET-01.3-EXP-02\rc1.json`
- `C:\Users\jnieves4\StatsHub-MCP\methodology\MET-01.5\continuacion\_reg\methodology\MET-01.3-EXP-02\rc10.json`
- `C:\Users\jnieves4\StatsHub-MCP\methodology\MET-01.5\continuacion\_reg\methodology\MET-01.3-EXP-02\rc11.json`
- `C:\Users\jnieves4\StatsHub-MCP\methodology\MET-01.5\continuacion\_reg\methodology\MET-01.3-EXP-02\rc12.json`
- `C:\Users\jnieves4\StatsHub-MCP\methodology\MET-01.5\continuacion\_reg\methodology\MET-01.3-EXP-02\rc13.json`
- `C:\Users\jnieves4\StatsHub-MCP\methodology\MET-01.5\continuacion\_reg\methodology\MET-01.3-EXP-02\rc14.json`
- `C:\Users\jnieves4\StatsHub-MCP\methodology\MET-01.5\continuacion\_reg\methodology\MET-01.3-EXP-02\rc15.json`
- `C:\Users\jnieves4\StatsHub-MCP\methodology\MET-01.5\continuacion\_reg\methodology\MET-01.3-EXP-02\rc16.json`
- `C:\Users\jnieves4\StatsHub-MCP\methodology\MET-01.5\continuacion\_reg\methodology\MET-01.3-EXP-02\rc17.json`
- `C:\Users\jnieves4\StatsHub-MCP\methodology\MET-01.5\continuacion\_reg\methodology\MET-01.3-EXP-02\rc18.json`
- `C:\Users\jnieves4\StatsHub-MCP\methodology\MET-01.5\continuacion\_reg\methodology\MET-01.3-EXP-02\rc19.json`
- `C:\Users\jnieves4\StatsHub-MCP\methodology\MET-01.5\continuacion\_reg\methodology\MET-01.3-EXP-02\rc2.json`
- `C:\Users\jnieves4\StatsHub-MCP\methodology\MET-01.5\continuacion\_reg\methodology\MET-01.3-EXP-02\rc20.json`
- `C:\Users\jnieves4\StatsHub-MCP\methodology\MET-01.5\continuacion\_reg\methodology\MET-01.3-EXP-02\rc21.json`
- `C:\Users\jnieves4\StatsHub-MCP\methodology\MET-01.5\continuacion\_reg\methodology\MET-01.3-EXP-02\rc22.json`
- `C:\Users\jnieves4\StatsHub-MCP\methodology\MET-01.5\continuacion\_reg\methodology\MET-01.3-EXP-02\rc23.json`
- `C:\Users\jnieves4\StatsHub-MCP\methodology\MET-01.5\continuacion\_reg\methodology\MET-01.3-EXP-02\rc3.json`
- `C:\Users\jnieves4\StatsHub-MCP\methodology\MET-01.5\continuacion\_reg\methodology\MET-01.3-EXP-02\rc4.json`
- `C:\Users\jnieves4\StatsHub-MCP\methodology\MET-01.5\continuacion\_reg\methodology\MET-01.3-EXP-02\rc5.json`
- `C:\Users\jnieves4\StatsHub-MCP\methodology\MET-01.5\continuacion\_reg\methodology\MET-01.3-EXP-02\rc6.json`
- `C:\Users\jnieves4\StatsHub-MCP\methodology\MET-01.5\continuacion\_reg\methodology\MET-01.3-EXP-02\rc7.json`
- `C:\Users\jnieves4\StatsHub-MCP\methodology\MET-01.5\continuacion\_reg\methodology\MET-01.3-EXP-02\rc8.json`
- `C:\Users\jnieves4\StatsHub-MCP\methodology\MET-01.5\continuacion\_reg\methodology\MET-01.3-EXP-02\rc9.json`
- `C:\Users\jnieves4\StatsHub-MCP\methodology\MET-01.5\continuacion\_reg\methodology\MET-01.3-EXP-02\regresar.py`
- `C:\Users\jnieves4\StatsHub-MCP\methodology\MET-01.5\continuacion\_reg\methodology\MET-01.3-EXP-02\repetir.py`
- `C:\Users\jnieves4\StatsHub-MCP\methodology\MET-01.5\continuacion\_reg\methodology\MET-01.3-EXP-02\resultados.json`
- `C:\Users\jnieves4\StatsHub-MCP\methodology\MET-01.5\continuacion\_reg\methodology\MET-01.3-EXP-02\resultados_regresion.json`
- `C:\Users\jnieves4\StatsHub-MCP\methodology\MET-01.5\continuacion\_reg\methodology\MET-01.3-EXP-02\resultados_rendimiento.csv`
- `C:\Users\jnieves4\StatsHub-MCP\methodology\MET-01.5\continuacion\_reg\methodology\MET-01.3-EXP-02\revision.json`
- `C:\Users\jnieves4\StatsHub-MCP\methodology\MET-01.5\continuacion\_reg\methodology\MET-01.3-EXP-02\series.py`
- `C:\Users\jnieves4\StatsHub-MCP\methodology\MET-01.5\continuacion\_reg\methodology\MET-01.3-EXP-02\util.py`
- `C:\Users\jnieves4\StatsHub-MCP\methodology\MET-01.5\continuacion\_reg\methodology\MET-01.3-EXP-02\variables.json`
- `C:\Users\jnieves4\StatsHub-MCP\methodology\MET-01.5\continuacion\_reg\methodology\MET-01.3-EXP-02\verificar.py`
- `C:\Users\jnieves4\StatsHub-MCP\methodology\MET-01.5\continuacion\_reg\methodology\MET-01.3-EXP-02\informe_tecnico.md`
- `C:\Users\jnieves4\StatsHub-MCP\methodology\MET-01.5\continuacion\_reg\methodology\MET-01.3-EXP-02\manifest.json`
- `C:\Users\jnieves4\StatsHub-MCP\methodology\MET-01.5\continuacion\_reg\methodology\MET-01.3-EXP-02\MET-01.3-EXP-02_evidencias_auditoria.zip`
- `C:\Users\jnieves4\StatsHub-MCP\methodology\MET-01.5\continuacion\_reg\methodology\MET-01.3-EXP-02\zip_sha256.txt`
