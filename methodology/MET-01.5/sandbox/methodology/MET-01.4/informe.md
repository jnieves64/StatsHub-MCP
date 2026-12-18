# MET-01.4-C · EXP-01 v1.0.0
## Dictamen experimental PASS
40 pruebas, 10 controles, 15 mutaciones detectadas en la serie final y 652 regresiones conformes. Se verificaron 67 elementos, 20 principios, 64 contratos, 4288 relaciones y 48 mediciones. Alcance sintético. Se recomienda auditoría independiente. Sin cierre definitivo ni declaración N3.

## Método y ejecución
Se utilizaron los dos textos reconstruidos v1.0.0 autorizados por el usuario, con tamaños y huellas verificadas en base4.py. Los originales históricos perdidos no se presuponen recuperados. Windows 26300, 3.15.3 (tags/v3.15.3:3c3c05e, Dec  8 2026, 12:38:11) [MSC v.1952 64 bit (AMD64)], Intel64 Family 6 Model 198 Stepping 2, GenuineIntel, 20 procesadores lógicos. Python aislado con biblioteca estándar y componentes locales. Sin consultas externas, autenticaciones, instalaciones ni uso de IA en ejecución. Se bloquearon las operaciones de socket del motor mediante gancho de auditoría. La declaración de aislamiento se basa en código y ejecución local, sin captura independiente de tráfico.

B01–03 construyen un universo por entidad, unidad, variable, periodo, modalidad y versión. Las tablas de conjuntos usan encuentro como clave abreviada dentro de ese contexto. Las revisiones conservan sus fuentes. AS_KNOWN aplica doble tiempo. En FM01 se ensaya C sin acreditar y con acreditación explícita a la extracción. B04–05 separan F1 del árbol opcional y distinguen últimas elegibles, ventana fija de D y ventana esperada R. La lista R es cronológica, identificada y conocida al corte. El marco desconocido produce razones incompletas. B06 conserva ocho denominadores. B07–08 usan racionales, normalización exacta y Decimal de 50 cifras para exponentes fraccionarios. Exponentes fuera de rango se limitan explícitamente. B09–10 comparan S y VS, bloquean revisiones incompatibles y conservan parentesco. B11 representa huecos sin imputar y separa calendario, encuentros y apariciones. B12 usa JSON canónico, SHA-256, configuración, instantánea y adaptador de perfiles. api4.Universe añade instantáneas inmutables y caché por contenido y configuración. Las ampliaciones precisan una razón y autorización del invocante.

El adaptador usa el catálogo entregado por MET-01.2 y la implementación de perfiles MET-01.3 EXP02. El perfil mantiene su semántica histórica. En FM11 ABSENT permanece en D, pero el perfil legado cuenta cuatro estadísticas disponibles. Se conservan las revisiones individuales en la muestra y una identidad de lote en el adaptador. Las seis salidas están en integracion.json. Las posiciones se interpretan en UTC. Los parámetros de ejemplos y ventanas son sintéticos. El límite de la racha posible no acredita continuidad.

## Trazabilidad y exactitud
Semilla 1401. oraculo.py no importa el motor. Las referencias racionales se conservan en texto exacto, junto con los IDs y estados. Tolerancia 1e-12 absoluta y relativa para contraste irracional. Los hashes del inventario congelado están en congelado.json. El hash de resultados de los dos procesos fue 74922a3dcbbac54c55dd12008e17ec9adc5c96fa3fdf4e970e31abe4c629ea20. Las matrices PT y EX guardan esperado y obtenido. El suplemento incluye 15 contrastes adicionales y 172 combinaciones variable-unidad de dominio y cobertura básica. Como contraste suplementario, se enumeraron 125 combinaciones de tres posiciones con cinco estados, cada una bajo tres ventanas. Las 375 comparaciones de conjuntos, IC07 y perfil fueron conformes. Las celdas de aplicabilidad son relaciones conceptuales, no 4288 ejecuciones aritméticas. Distribución {'APPLICABLE': 1920, 'CONDITIONAL': 2316, 'NOT_APPLICABLE': 52}.

| Suite | Casos | SHA-256 matemático |
|---|---:|---|
| MET-01.2 | 205 | 548b0665208369f3ff830241a4df9779fde011f4e16afb78ac28e1c34b64177d |
| MET-01.3 | 260 | 9b5c2747592417eb5132b116a4b9cf1a23b85ec5c53b50c4b890cd1ee85c1b87 |
| MET-01.3-EXP-02 | 187 | 52e12915db7189d57d55b60d3dd329a67689af5f880d5cd0f7be9e429283c161 |

Se ejecutaron las suites en copias aisladas con archivos de entrada contrastados por manifiesto. EXP02 reejecutó las dos ramas, la regresión anidada, las 24 mediciones históricas con sus semillas mediante la función original measure y el cierre original. Los subcasos se compararon íntegros con los registros previos. El oráculo histórico de EXP01 conserva sus dos discrepancias iniciales de FD01 y las correcciones autorizadas ya presentes en esa suite.

## Criterios
| Criterio | Resultado | Evidencia |
|---|---|---|
| CA-M01 | PASS | entradas_hash.json |
| CA-M02 | PASS | trazabilidad.csv |
| CA-M03 | PASS | aplicabilidad.csv EX-M08 |
| CA-M04 | PASS | PT-M01 PT-M02 PT-M03 PT-M04 PT-M05 PT-M06 |
| CA-M05 | PASS | PT-M01 PT-M06 EX-M03 |
| CA-M06 | PASS | PT-M11 PT-M31 |
| CA-M07 | PASS | PT-M12 PT-M13 PT-M14 PT-M15 |
| CA-M08 | PASS | PT-M07 PT-M08 PT-M09 PT-M10 EX-M02 |
| CA-M09 | PASS | PT-M16 PT-M17 PT-M18 PT-M19 EX-M02 |
| CA-M10 | PASS | PT-M20 |
| CA-M11 | PASS | PT-M21 PT-M22 PT-M23 |
| CA-M12 | PASS | PT-M24 EX-M05 |
| CA-M13 | PASS | PT-M25 PT-M26 PT-M27 PT-M28 EX-M06 |
| CA-M14 | PASS | PT-M29 PT-M30 |
| CA-M15 | PASS | PT-M31 PT-M32 |
| CA-M16 | PASS | PT-M35 |
| CA-M17 | PASS | PT-M33 PT-M36 PT-M37 |
| CA-M18 | PASS | PT-M34 EX-M02 |
| CA-M19 | PASS | PT-M38 PT-M39 EX-M09 EX-M10 |
| CA-M20 | PASS | PT-M40 |
| CA-M21 | PASS | resultados_PT.csv y resultados_EX.csv |
| CA-M22 | PASS | resultados_MUT.csv y regresiones.csv |
| CA-M23 | PASS | benchmark_tiempo.csv y benchmark_memoria.csv |
| CA-M24 | PASS | antes.json, despues.json, manifest.json, verificar4.py |

## Rendimiento
| Escenario | Modo | Observaciones únicas | Muestras | Perfiles | Mediana s | Pico Python bytes |
|---|---|---:|---:|---:|---:|---:|
| 1 | constructor | 5000 | 400 | 0 | 0.0881 | 227234 |
| 1 | CORE | 5000 | 400 | 400 | 0.1956 | 269817 |
| 1 | FULL | 5000 | 400 | 400 | 0.3301 | 293891 |
| 2 | constructor | 50000 | 3000 | 0 | 0.8797 | 452324 |
| 2 | CORE | 50000 | 3000 | 3000 | 1.7678 | 494255 |
| 2 | FULL | 50000 | 3000 | 3000 | 3.0731 | 518771 |
| 3 | constructor | 200000 | 16000 | 0 | 6.8427 | 453046 |
| 3 | CORE | 200000 | 16000 | 16000 | 20.234 | 495659 |
| 3 | FULL | 200000 | 16000 | 16000 | 44.4759 | 522177 |
| 4 | constructor | 1000000 | 50000 | 0 | 58.8497 | 884954 |
| 4 | CORE | 1000000 | 50000 | 50000 | 97.3197 | 929407 |
| 4 | FULL | 1000000 | 50000 | 50000 | 147.4071 | 964729 |

Cada fila resume tres ejecuciones temporales y una de memoria separada. Se procesaron 832800 muestras y 555200 perfiles en la serie aceptada. Las ventanas LAST sobre un universo compartido tienen tamaños consecutivos desde 3 hasta 6, 8, 10 o 12. El generador usa los 200 valores congelados y un desplazamiento determinista por entidad. Las observaciones únicas son por corrida. Los hashes concatenan los identificadores de las muestras y se comparan dentro de cada configuración. Se verifica el perfil mediante modo, selección, n y media. Las mediciones usan el constructor y adaptador directos, sin la caché adicional de api4, sin escritura masiva de perfiles. Se limitaron los trabajadores concurrentes a 12. La ejecución instrumentada comenzó antes de corregir la normalización UTC de expand, función que no interviene en el benchmark. Los caminos medidos permanecieron iguales en las series aceptadas. La carga del equipo afecta la latencia. Los picos corresponden a tracemalloc por proceso, no a RAM total. No se acredita SLA ni extrapolación a datos reales.

## Hallazgos y límites
- HA-19 — Eje omitido o índice ausente afecta al cálculo temporal. Se mantiene media independiente.
- HA-20 — Continuidad por eje. El hueco interrumpe racha confirmada y permite solo un límite superior. ACF convencional requiere regularidad.
- HA-21 — Separación del marco esperado y registros recibidos. En FM11 hay cinco participaciones y cuatro valores válidos.
- HA-07/08/09 — Registro previo, dominios e identidad explícitos. No se alteraron las investigaciones anteriores.
- HA-10/18 — Sin nueva política de exposición cero ni resolución de HA18.
- INC-01 — La copia inicial omitía principios_descriptivos.csv. Se incorporó desde el origen verificado y se repitieron inventarios y comprobaciones afectadas. El exportador distingue estado semántico de resultado de prueba.
- INC-02 — FM08 conserva racionales codificados en JSON. El lector del fixture reconstruye Fraction antes de componer.
- INC-03 — Se normalizó el contexto temporal al reutilizar la configuración en expansión. El primer intento mezcló Z y +00:00.
- INC-04 — MUT01 sobrevivió inicialmente por el segundo corte de la ventana ALL. PT06 comprueba ahora admisión en D con los mismos IDs congelados.
- INC-06 — El informe buscaba el hash de proceso en la raíz. Se corrigió la ruta de lectura y se revalidó el cierre.
- INC-05 — El primer resumen comparaba hashes entre perfiles distintos. Se exige identidad por modo y misma carga entre modos. Tiempos preliminares descartados por concurrencia con memoria.

La validación cubre los casos ensayados y no demuestra ausencia de otros fallos. Las entradas requieren el esquema indicado, ejes y metadatos externos conocidos, sin inferir facultades comerciales ni continuidad no documentada. La cobertura de temporalidad para grupos sin eje suficiente se marca incompleta. El tamaño efectivo no establece independencia ni suficiencia estadística. Sin modelos predictivos, estimaciones de valor esperado ni recomendaciones deportivas.

## Preservación y reproducción
Se compararon 7410 archivos mediante SHA-256. Las 704 exclusiones incluyen metadatos técnicos de control de versiones, entorno virtual, temporal restringido y potenciales credenciales o cachés de transporte. No se atribuye igualdad binaria a las exclusiones. Las rutas sensibles de exclusión están identificadas por hash. Los directorios de ejecución aislada y los archivos de trabajo intermedios quedan fuera del ZIP. Véanse reproducir.md, entradas_hash.json y manifest.json. El verificador autónomo comprueba matrices y paquete.
