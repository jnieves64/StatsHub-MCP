# MET-01.3-EXP-01 v1.0.0 · Informe técnico

## Dictamen
Resultados comprobados en datos sintéticos. Se esperaban 260 subcasos, se ejecutaron 260 y se aprobaron 260. 16 de 16 criterios conformes. Recomiendo aprobación técnica del alcance sintético para revisión en MET-01.3-D.

## Entorno y arquitectura
Windows 11 AMD64, 3.15.3 (tags/v3.15.3:3c3c05e, Dec  8 2026, 12:38:11) [MSC v.1952 64 bit (AMD64)]. Intérprete `C:\Users\jnieves4\StatsHub-MCP\methodology\MET-01.2\.venv\Scripts\python.exe`. Solo biblioteca estándar. local.py aísla la ejecución y bloquea eventos de socket. entrada.py valida y selecciona familias. estadistica.py calcula, diagnostico.py integra y bateria.py contrasta. oraculo.py utiliza estadísticas estándar y álgebra racional independientes del motor. plan.py y adenda.py contienen los demás oráculos explícitos. El catálogo agrupa 42 procedimientos en diez familias y la matriz evalúa 64 contratos por familia. Las restricciones específicas se leen junto con el catálogo. El desglose de los 12 principios se encuentra en principios_descriptivos.csv. La matriz de trazabilidad indica muestra, operación y vínculos directos o de familia para controles transversales.

## Resultados finales
|Grupo|Esperados|Ejecutados|Aprobados|Estado|
|---|---:|---:|---:|---|
|PT-D01|3|3|3|PASS|
|PT-D02|13|13|13|PASS|
|PT-D03|4|4|4|PASS|
|PT-D04|3|3|3|PASS|
|PT-D05|4|4|4|PASS|
|PT-D06|6|6|6|PASS|
|PT-D07|7|7|7|PASS|
|PT-D08|3|3|3|PASS|
|PT-D09|2|2|2|PASS|
|PT-D10|2|2|2|PASS|
|PT-D11|4|4|4|PASS|
|PT-D12|3|3|3|PASS|
|PT-D13|6|6|6|PASS|
|PT-D14|2|2|2|PASS|
|PT-D15|2|2|2|PASS|
|PT-D16|23|23|23|PASS|
|PT-D17|8|8|8|PASS|
|PT-D18|6|6|6|PASS|
|PT-D19|1|1|1|PASS|
|PT-D20|4|4|4|PASS|
|PT-D21|7|7|7|PASS|
|PT-D22|5|5|5|PASS|
|PT-D23|1|1|1|PASS|
|PT-D24|3|3|3|PASS|
|PT-D25|12|12|12|PASS|
|PT-D26|1|1|1|PASS|
|PT-D27|5|5|5|PASS|
|PT-D28|77|77|77|PASS|
|PT-D29|3|3|3|PASS|
|EX-D01|2|2|2|PASS|
|EX-D02|3|3|3|PASS|
|EX-D03|2|2|2|PASS|
|EX-D04|1|1|1|PASS|
|EX-D05|8|8|8|PASS|
|PT-D30|1|1|1|PASS|
|EX-D06|10|10|10|PASS|
|EX-D07|1|1|1|PASS|
|EX-D08|12|12|12|PASS|

## Diferencias y decisiones
Se verificaron 57 referencias antes del motor. Dos discrepancias de FD-01 quedaron bloqueadas hasta la autorización recogida en aclaracion.md. El inventario inicial contenía 252 casos. La adenda corrigió exclusivamente dos referencias y agregó ocho controles de los hallazgos. Se conservaron ambos inventarios. En la primera pasada EX-D03 devolvió CV flotante en dos casos exactos. Se corrigió la extracción racional. Tras el desbloqueo, dos casos de PT-D17 mostraron el mismo problema de tipo o precisión en la asimetría. Se combinó el radicando antes de extraer la raíz. No cambiaron tolerancias ni expectativas para esos errores. Los archivos inicial_, bloqueado_ y forma_ conservan las etapas, y preliminar_rc.csv la primera medición. Diferencias finales fuera de tolerancia o de igualdad exacta en 0 casos.

## Mutaciones transitorias
|ID|Detector|Control|Resultado alterado|Detectada|
|---|---|---|---|---|
|1|PT-D02 · seis estados|[4, 0]|[4, 0, 0]|True|
|2|PT-D09 · [0, 1, 1, 2, 3, 5]|16/5|8/3|True|
|3|PT-D05 · modes1|[1, 2]|[1]|True|
|4|PT-D04 · P50|1|3/2|True|
|5|PT-D20 · 2|[2, 3, 1, 4, 3]|[3, 3, 1, 4, 3]|True|
|6|PT-D21 · FD06|['3', '150', '50', '27/5', '22/3', 9]|['3', '150', '50', '22/3', '22/3', 9]|True|
|7|PT-D22 · avg|['NOT_APPLICABLE', 'NOT_APPLICABLE', '2', '3', '4']|['NOT_APPLICABLE', 'NOT_APPLICABLE', '4', '3', '2']|True|
|8|PT-D27 · original|[1, 2, 2, 3, 3, 3, 4, 4, 5, 20]|[1, 2, 2, 3, 3, 3, 4, 4, 5]|True|
|9|PT-D28 · duplicado|INVALID|[2, 2]|True|
|10|PT-D28 · desconocida|INVALID|[2]|True|

## Regresión e independencia
Se contrastaron 205 casos anteriores. Conformidad True. Hashes de las dos copias ejecutadas `['548b0665208369f3ff830241a4df9779fde011f4e16afb78ac28e1c34b64177d', '548b0665208369f3ff830241a4df9779fde011f4e16afb78ac28e1c34b64177d']`. La primera creación de carpeta temporal recibió acceso denegado antes de copiar datos. Se usó una carpeta local nueva y se retiró tras la regresión. Quedó un directorio temporal inaccesible de ese intento, excluido del paquete.

Procesos actuales [14224, 8104]. SHA-256 de A y B respectivamente `9b5c2747592417eb5132b116a4b9cf1a23b85ec5c53b50c4b890cd1ee85c1b87` y `9b5c2747592417eb5132b116a4b9cf1a23b85ec5c53b50c4b890cd1ee85c1b87`. PID y reloj quedan en archivos separados. La regresión y el rendimiento se verifican aparte.

## Rendimiento sintético
El identificador termina en el número de repetición. Preparación, validación, cálculo, serialización y total en segundos. Memoria máxima Python y salida en bytes. Obs indica observaciones por perfil.

|Escenario|Semilla|Perfiles|Obs|Completos|Preparación|Validación|Cálculo|Serialización|Total|Perfiles/s|Obs/s|Pico|Salida|
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
|RC-01.1|13101|100|20|100|0.004110799578484148|0.008580800145864487|0.017191599938087165|0.0056518997880630195|0.03574809996644035|2797.351470256549|55947.029405130976|39240|17211|
|RC-01.2|13102|100|20|100|0.004150999651756138|0.007784300018101931|0.01711219985736534|0.005738599982578307|0.034974000009242445|2859.266883215342|57185.33766430685|26874|17210|
|RC-01.3|13103|100|20|100|0.004104599938727915|0.007892999914474785|0.01703840005211532|0.0057555995299480855|0.034978599986061454|2858.8908658393643|57177.81731678728|26810|17486|
|RC-02.1|13201|500|50|500|0.04920289962319657|0.09664370043901727|0.1780836991383694|0.030375600152183324|0.35528110002633184|1407.3363316059938|70366.8165802997|65738|96983|
|RC-02.2|13202|500|50|500|0.04912950046127662|0.09324670035857707|0.18075909925391898|0.030744900344870985|0.35486959997797385|1408.9682520876236|70448.41260438118|62106|97160|
|RC-02.3|13203|500|50|500|0.04872580000665039|0.09326529985992238|0.17901420034468174|0.03058979962952435|0.3525565000018105|1418.2123999910152|70910.61999955076|62170|97212|
|RC-03.1|13301|2000|50|2000|0.19385649875039235|0.3710165997617878|0.7110802006791346|0.12207429966656491|1.4021804999792948|1426.3498886409652|71317.49443204826|62188|389810|
|RC-03.2|13302|2000|50|2000|0.4047003991436213|0.7651002004276961|1.456609798478894|0.2520488995942287|2.886982200026978|692.76492247902|34638.246123951|62188|389869|
|RC-03.3|13303|2000|50|2000|0.5393044985248707|1.0236248003784567|1.9761700996896252|0.34699939988786355|3.8989946999936365|512.9527362535948|25647.636812679742|62220|390105|
|RC-04.1|13401|5000|100|5000|2.8350645003374666|5.523098100908101|9.73391189967515|0.9664193993667141|19.0972277999972|261.81810534829214|26181.810534829212|128386|1055077|
|RC-04.2|13402|5000|100|5000|2.6222763024270535|4.97895889938809|9.02857120137196|0.8887608998338692|17.552843599987682|284.8541304158552|28485.413041585518|122418|1054953|
|RC-04.3|13403|5000|100|5000|2.284033300471492|4.303482600022107|7.762397097714711|0.7727812032098882|15.162644999974873|329.75776983555875|32975.77698355588|122458|1055800|

## Criterios
|ID|Estado|Evidencia|
|---|---|---|
|CA-D01|PASS|PT-D01 a D30|
|CA-D02|PASS|EX-D01 a D08|
|CA-D03|PASS|Inventario autorizado y oráculo|
|CA-D04|PASS|PT-D28 y matriz|
|CA-D05|PASS|PT-D01, D02, D19 y mutación 1|
|CA-D06|PASS|Tamaños mínimos, ceros, exposición y constantes|
|CA-D07|PASS|PT-D27 y mutación 8|
|CA-D08|PASS|PT-D28 y mutaciones 9 y 10|
|CA-D09|PASS|PT-D22 a D26 y EX-D02|
|CA-D10|PASS|PT-D26 y D29, esquema DG|
|CA-D11|PASS|Catálogo y PD|
|CA-D12|PASS|PT-D30 y A/B|
|CA-D13|PASS|regresion.json|
|CA-D14|PASS|antes.json y despues.json|
|CA-D15|PASS|Revisión manual de comandos e importaciones y gancho de auditoría local|
|CA-D16|PASS|Manifiesto y verificación separada|

## Integridad, antecedentes y límites
7055 archivos previos y 7055 posteriores. Diferencias de ruta o SHA-256 fuera del experimento en 0 archivos. No hubo instalaciones, llamadas externas, autenticaciones, ejecución del cliente, cambios globales ni commits. CA-D15 se apoya en revisión local de código y comandos, sin monitorización externa.

La aprobación N3 de MET-01.2 y los hallazgos provienen de la dirección. La regresión es comprobación local. HA-07 bloquea identificadores desconocidos, HA-08 separa dominios y HA-09 detecta duplicados y solapamientos en la nueva capa. Los tres permanecen abiertos en origen. HA-10 se bloquea conservadoramente ante exposición cero y se remite a MET-01.5. No se modificó MET-01.2.

No se evaluaron validez empírica, capacidad predictiva, homologación con StatsHub, equivalencia con Betano, suficiencia de muestras reales, preparación para producción ni cumplimiento integral de 60 minutos. Las velocidades corresponden al subconjunto de operaciones de protocolo.md. No hay inferencia de cambio estructural.

## PowerShell
La primera orden Python comprueba las evidencias. La segunda repite en una carpeta nueva y requiere el repositorio original intacto.

```powershell
Set-Location -LiteralPath 'C:\Users\jnieves4\StatsHub-MCP\methodology\MET-01.3'
& 'C:\Users\jnieves4\StatsHub-MCP\methodology\MET-01.2\.venv\Scripts\python.exe' -I -B local.py verificar.py
& 'C:\Users\jnieves4\StatsHub-MCP\methodology\MET-01.2\.venv\Scripts\python.exe' -I -B local.py ejecutar.py
```

## Archivos
- `C:\Users\jnieves4\StatsHub-MCP\methodology\MET-01.3\A.json`
- `C:\Users\jnieves4\StatsHub-MCP\methodology\MET-01.3\A_meta.json`
- `C:\Users\jnieves4\StatsHub-MCP\methodology\MET-01.3\B.json`
- `C:\Users\jnieves4\StatsHub-MCP\methodology\MET-01.3\B_meta.json`
- `C:\Users\jnieves4\StatsHub-MCP\methodology\MET-01.3\aclaracion.md`
- `C:\Users\jnieves4\StatsHub-MCP\methodology\MET-01.3\adenda.py`
- `C:\Users\jnieves4\StatsHub-MCP\methodology\MET-01.3\antes.json`
- `C:\Users\jnieves4\StatsHub-MCP\methodology\MET-01.3\base.py`
- `C:\Users\jnieves4\StatsHub-MCP\methodology\MET-01.3\bateria.py`
- `C:\Users\jnieves4\StatsHub-MCP\methodology\MET-01.3\bloqueado_A.json.txt`
- `C:\Users\jnieves4\StatsHub-MCP\methodology\MET-01.3\bloqueado_A_meta.json.txt`
- `C:\Users\jnieves4\StatsHub-MCP\methodology\MET-01.3\bloqueado_B.json.txt`
- `C:\Users\jnieves4\StatsHub-MCP\methodology\MET-01.3\bloqueado_B_meta.json.txt`
- `C:\Users\jnieves4\StatsHub-MCP\methodology\MET-01.3\catalogo.py`
- `C:\Users\jnieves4\StatsHub-MCP\methodology\MET-01.3\catalogo_procedimientos.csv`
- `C:\Users\jnieves4\StatsHub-MCP\methodology\MET-01.3\catalogo_procedimientos.json`
- `C:\Users\jnieves4\StatsHub-MCP\methodology\MET-01.3\congelar.py`
- `C:\Users\jnieves4\StatsHub-MCP\methodology\MET-01.3\criterios_aceptacion.md`
- `C:\Users\jnieves4\StatsHub-MCP\methodology\MET-01.3\despues.json`
- `C:\Users\jnieves4\StatsHub-MCP\methodology\MET-01.3\diagnostico.py`
- `C:\Users\jnieves4\StatsHub-MCP\methodology\MET-01.3\dimensiones_diagnosticas.json`
- `C:\Users\jnieves4\StatsHub-MCP\methodology\MET-01.3\ejecutar.py`
- `C:\Users\jnieves4\StatsHub-MCP\methodology\MET-01.3\entrada.py`
- `C:\Users\jnieves4\StatsHub-MCP\methodology\MET-01.3\estadistica.py`
- `C:\Users\jnieves4\StatsHub-MCP\methodology\MET-01.3\fixtures.json`
- `C:\Users\jnieves4\StatsHub-MCP\methodology\MET-01.3\forma_A.json.txt`
- `C:\Users\jnieves4\StatsHub-MCP\methodology\MET-01.3\forma_A_meta.json.txt`
- `C:\Users\jnieves4\StatsHub-MCP\methodology\MET-01.3\forma_B.json.txt`
- `C:\Users\jnieves4\StatsHub-MCP\methodology\MET-01.3\forma_B_meta.json.txt`
- `C:\Users\jnieves4\StatsHub-MCP\methodology\MET-01.3\forma_estadistica.py.txt`
- `C:\Users\jnieves4\StatsHub-MCP\methodology\MET-01.3\fuentes.md`
- `C:\Users\jnieves4\StatsHub-MCP\methodology\MET-01.3\fundamento_teorico.md`
- `C:\Users\jnieves4\StatsHub-MCP\methodology\MET-01.3\hallazgos.csv`
- `C:\Users\jnieves4\StatsHub-MCP\methodology\MET-01.3\informe.py`
- `C:\Users\jnieves4\StatsHub-MCP\methodology\MET-01.3\inicial_A.json.txt`
- `C:\Users\jnieves4\StatsHub-MCP\methodology\MET-01.3\inicial_A_meta.json.txt`
- `C:\Users\jnieves4\StatsHub-MCP\methodology\MET-01.3\inicial_B.json.txt`
- `C:\Users\jnieves4\StatsHub-MCP\methodology\MET-01.3\inicial_B_meta.json.txt`
- `C:\Users\jnieves4\StatsHub-MCP\methodology\MET-01.3\inicial_estadistica.py.txt`
- `C:\Users\jnieves4\StatsHub-MCP\methodology\MET-01.3\inventario.json`
- `C:\Users\jnieves4\StatsHub-MCP\methodology\MET-01.3\inventario_autorizado.json`
- `C:\Users\jnieves4\StatsHub-MCP\methodology\MET-01.3\local.py`
- `C:\Users\jnieves4\StatsHub-MCP\methodology\MET-01.3\matriz_aplicabilidad.csv`
- `C:\Users\jnieves4\StatsHub-MCP\methodology\MET-01.3\matriz_pruebas.csv`
- `C:\Users\jnieves4\StatsHub-MCP\methodology\MET-01.3\matriz_trazabilidad.csv`
- `C:\Users\jnieves4\StatsHub-MCP\methodology\MET-01.3\mutaciones.json`
- `C:\Users\jnieves4\StatsHub-MCP\methodology\MET-01.3\oraculo.py`
- `C:\Users\jnieves4\StatsHub-MCP\methodology\MET-01.3\paquete.py`
- `C:\Users\jnieves4\StatsHub-MCP\methodology\MET-01.3\plan.py`
- `C:\Users\jnieves4\StatsHub-MCP\methodology\MET-01.3\preliminar_rc.csv`
- `C:\Users\jnieves4\StatsHub-MCP\methodology\MET-01.3\principios_descriptivos.csv`
- `C:\Users\jnieves4\StatsHub-MCP\methodology\MET-01.3\protocolo.md`
- `C:\Users\jnieves4\StatsHub-MCP\methodology\MET-01.3\referencias.json`
- `C:\Users\jnieves4\StatsHub-MCP\methodology\MET-01.3\regresion.json`
- `C:\Users\jnieves4\StatsHub-MCP\methodology\MET-01.3\regresion.py`
- `C:\Users\jnieves4\StatsHub-MCP\methodology\MET-01.3\rendimiento.py`
- `C:\Users\jnieves4\StatsHub-MCP\methodology\MET-01.3\resultados.json`
- `C:\Users\jnieves4\StatsHub-MCP\methodology\MET-01.3\resultados_rendimiento.csv`
- `C:\Users\jnieves4\StatsHub-MCP\methodology\MET-01.3\revision.json`
- `C:\Users\jnieves4\StatsHub-MCP\methodology\MET-01.3\verificar.py`
- `C:\Users\jnieves4\StatsHub-MCP\methodology\MET-01.3\informe_tecnico.md`
- `C:\Users\jnieves4\StatsHub-MCP\methodology\MET-01.3\manifest.json`
- `C:\Users\jnieves4\StatsHub-MCP\methodology\MET-01.3\MET-01.3_evidencias_auditoria.zip`
- `C:\Users\jnieves4\StatsHub-MCP\methodology\MET-01.3\zip_sha256.txt`
