# SGC-01.1-EXP-01 v1.0.0 · Inventario retrospectivo

## Resultado
El proyecto se localizó en `C:\Users\jnieves4\StatsHub-MCP` por resolución de la ruta de trabajo y comprobación de sus directorios. El diagnóstico cubre 7299 archivos regulares identificados por metadatos. Se cotejaron 6392 pares de huellas, sin altas, bajas ni cambios detectados fuera del árbol nuevo. Se dejaron 907 archivos sin leer por exclusión preventiva. No se afirma integridad de su contenido.

**MET-01.4 sigue bloqueada documentalmente.** No se halló una copia local verificable de MET-01.4-B ni del protocolo íntegro. Faltan los bloques detallados en diagnostico_MET-01.4.md. Los textos de la conversación no se incorporaron como fuentes normativas. Este resultado no completa el SGC.

## Investigaciones
Entre 52 entradas de búsqueda hay nueve investigaciones o planes con documentación propia inequívoca. Cuatro corresponden a INV-04.1 a INV-04.4. INV-05 es una propuesta de arquitectura e INV-06 solo dispone de un plan. MET-01.2-EXP-01 y ambos experimentos de MET-01.3 conservan evidencia de implementación y resultados declarados de 205, 260 y 187 casos. Ningún ensayo fue reejecutado. INV-03 aparece como antecedente en INV-05, informe_arquitectonico.md L11. Para las seis pruebas técnicas, la coincidencia de números con PT-01 a PT-06 de INV-04.2 es parcial y requiere confirmación. No se encontró una especificación propia de REQ-01.1 a REQ-01.8.

Existen 61 pendientes de recuperación o verificación, incluidos registros de etapa y subbloques que se solapan. No equivalen a documentos únicos perdidos. Como prioridad, recuperar MET-01.4-A y B, el protocolo y los anexos, así como el dictamen que sustente HA-19 a HA-21. Después recuperar los requisitos y las actas de revisión. Ningún PASS de ejecución se utiliza como evidencia de aprobación.

## Clasificación y procedencia
Se clasificaron 456 archivos locales, incluidos tres ZIP, y 146 entradas internas, para 602 registros. Hay 143 artefactos locales ID-01 recuperados en la misma versión distribuida, con coincidencia de copia local, manifiesto y SHA-256 previo del ZIP. La huella de distribución previamente comunicada se conserva en diagnostico.py, sin firma independiente. La clasificación solo acredita el artefacto experimental. Las otras 459 filas quedan pendientes de verificación de originalidad, incluidas las copias internas. Se distinguen AP-01 y AP-05. No se infieren aprobaciones de fechas del sistema, nombres o resultados. Los registros ID-03, ID-05 e ID-07 se aplican al alcance documental de investigaciones y faltantes. No se consolidaron textos.

Las fuentes candidatas incluyen contratos y catálogos, protocolos y criterios, principios, decisiones propuestas de INV-05, políticas y la aclaración de FD-01. decisiones_localizadas.csv separa 14 ADR propuestas y una corrección metodológica cuya autorización se reporta en aclaracion.md L2. Hay 11 hallazgos únicos, HA-07 a HA-17, en 15 filas. Los cuatro repetidos conservan el seguimiento de dos experimentos.

Las 6922 referencias son coincidencias estáticas de identificadores, nombres, importaciones, enlaces de manifiesto y primeras menciones por categoría. El localizador L corresponde a una línea física. En JSON compacto L1 puede abarcar todo el archivo. Los nombres detectados no garantizan que se resuelva un vínculo. El campo versión solo conserva una declaración identificable. El análisis no decide equivalencia semántica entre textos.

## Paquetes históricos
|Ruta|Entradas|SHA-256|
|---|---:|---|
|methodology/MET-01.2/MET-01.2_evidencias_auditoria.zip|25|ff46bf768242b3d0f15ad0e941d20371f8c6409d98d29a7c606f3a5adc331cf2|
|methodology/MET-01.3-EXP-02/MET-01.3-EXP-02_evidencias_auditoria.zip|59|8551ad5335c3c2f7daf649cbc8e411c3ce7064b93c69d60843d787c7825d7ff4|
|methodology/MET-01.3/MET-01.3_evidencias_auditoria.zip|62|d71c498f926638aa45ddbad37adc210584263090cddeaf7665a2be1e91dcbbfe|

Las 146 entradas coinciden con sus copias locales. Se verificaron 143 hashes declarados por los manifiestos y tres manifiestos sin entrada propia. No se detectaron rutas inseguras, CRC fallidos, discrepancias de hash ni inspecciones parciales. No se extrajeron archivos ni se ejecutó código de los ZIP. Los límites son 2000 entradas, 16 MiB por entrada, 128 MiB descomprimidos por paquete y razón máxima de 300 a 1. Se rechazan rutas absolutas o ambiguas, recorridos ascendentes, enlaces, colisiones y cifrado.

## Duplicados y versiones
En disco hay 159 grupos SHA-256 que reúnen 580 archivos y 421 copias adicionales. Al añadir entradas históricas se obtienen 278 grupos y 567 copias adicionales. El cálculo incluye intermedios con hash. No se eliminó ningún duplicado.

Hay 49 nombres con contenido diferente. Son candidatos a revisión, no contradicciones demostradas. Se registraron cuatro relaciones documentadas, entre ellas la discrepancia inicial de FD-01 y el cambio en PT-D58. Se preservan las variantes. Ninguna se eligió como norma. La revisión automática no descarta contradicciones conceptuales no codificadas.

## Alcance e integridad
Se utilizó Python 3.15.3 con biblioteca estándar, sin ejecutar código previo, instalar, autenticar, consultar servicios, sincronizar ni modificar el control de versiones. El inventario evita enlaces y puntos de reanálisis. Se excluyeron del contenido 701 archivos potencialmente relacionados con transporte, 188 internos de Git y 18 de acceso o autenticación. La exclusión se hace por ruta y tipo, sin buscar valores de credenciales en esos archivos. Las exclusiones documentales con huella incluyen 5916 intermedios, 11 auxiliares y 9 componentes de entorno o caché. La carpeta restringida de EXP-01 quedó registrada como inaccesible para Python. Dos listados autorizados externos al entorno restringido, solo de nombres y atributos, confirmaron que estaba vacía. No se contabiliza como protegida. No se accedió a carpetas personales externas.

El ZIP de fuentes contiene 183 archivos textuales con sus rutas de proyecto. Se omitieron contenedores repetidos, datos auxiliares, registros de transporte, inventarios históricos de rutas internas y material de operación. exclusiones.csv indica motivos por alcance. La recopilación se limita a documentos técnicos, evidencias autorizadas y material sintético. No se guardaron respuestas deportivas reales ni se transfirió material. El paquete de auditoría incluye los 17 entregables y los scripts. El manifiesto registra la huella del paquete de fuentes sin anidarlo. La huella del ZIP de auditoría se calcula externamente para evitar autorreferencia.

## Aceptación
|Criterio|Estado|Evidencia|
|---|---|---|
|CA-S01|PASS|Raíz resuelta y directorios de proyecto presentes|
|CA-S02|PASS|exclusiones.csv y estados de alcance|
|CA-S03|PASS|inventario_archivos.csv e inventario_documental.csv|
|CA-S04|PASS|inventario_investigaciones.csv y referencias_documentales.csv|
|CA-S05|PASS|Procedencia por fila y cotejo de manifiestos|
|CA-S06|PASS|duplicados_exactos.csv y conflictos_versiones.csv|
|CA-S07|PASS|pendientes_documentales.csv|
|CA-S08|PASS|diagnostico_MET-01.4.md y quince bloques|
|CA-S09|PASS|Inventarios iguales en el alcance verificable|
|CA-S10|PASS|Inspección de comandos y módulos estándar|
|CA-S11|PASS|Exclusiones preventivas por rutas, tipología y selección de fuentes|
|CA-S12|PASS|Verificación independiente de ambos ZIP, manifiesto y CRC|

PASS en CA-S12 requiere además que verificar.py finalice correctamente. Los faltantes identificados no invalidan el diagnóstico. Las restricciones operativas se acreditan mediante revisión de acciones y scripts, sin monitorización independiente del equipo.

## Verificación local
Desde el árbol experimental, con los dos paquetes presentes, ejecutar en PowerShell

```powershell
Set-Location -LiteralPath 'C:\Users\jnieves4\StatsHub-MCP\knowledge_bootstrap\SGC-01.1'
& 'C:\Users\jnieves4\StatsHub-MCP\methodology\MET-01.2\.venv\Scripts\python.exe' -I -B -S verificar.py
```

Para reproducir el inventario en una copia limpia del mismo proyecto se utilizan los scripts de este paquete en el mismo directorio relativo y sin salidas previas. Usar el intérprete indicado con -B -S para que se puedan importar los módulos hermanos. El orden es alcance.py antes, inventario.py, diagnostico.py, alcance.py despues e informe.py. La comprobación adicional de la carpeta restringida corresponde a esta ejecución y debe documentarse de nuevo en una repetición. No se creó knowledge/ ni se inició MET-01.4.
