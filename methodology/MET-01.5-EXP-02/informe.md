# MET-01.5-EXP-02 · Informe correctivo v1.0.0

Dictamen experimental PASS, condicionado a la verificación externa del ZIP. Los diez criterios se detallan en criterios.json. Alcance sintético y focalizado. Se mantiene N2 y se recomienda auditoría independiente MET-01.5-D. HA-10 y HA-27 a HA-31 quedan pendientes de decisión. No se inició MET-01.6.

## Preservación

Se comprobó el protocolo de 13.855 bytes y las cinco entradas de su sección 1. Se verificaron los CRC y manifiestos, la correspondencia de los 41 miembros iniciales y los inventarios de EXP-01. Los 317 hashes de antes.json y despues.json cubren los archivos declarados en el inventario previo de 261 elementos, los archivos raíz de EXP-01 y los de su continuación, incluidos los dos ZIP. Se excluyeron entornos, cachés, temporales, copias de trabajo recursivas y archivos fuera del alcance. Los hashes de las seis entradas se informan por separado. Las dependencias se cargaron en copias locales. No se usaron fuentes externas ni datos reales.

## Verificación funcional

20 PC satisfactorias. inicial.json conserva la reproducción original por posición de pc.json. base.json es la repetición idéntica tras el sellado. Las excepciones originales se identifican por tipo. resultados.json contiene los contrastes finales de los dos procesos, incluidas 16 FE, 30 PT y 8 EX. Los criterios utilizan igualdad racional exacta y tolerancia absoluta y relativa 1e-12 para valores no racionales.

- HA-27, PC01–04. La revisión futura daba 105 y R90 63. El adaptador utiliza materialización de MET-01.4-EXP-02 por prioridad de revisión, metadatos disponibles y corte UTC. Resultado 9, 27/5 y 32/5. Una revisión efectiva nueva da 10 y 6. Las contradicciones de igual prioridad bloquean el resultado. Se requieren fechas explícitas de fin, disponibilidad y marco. Las marcas por atributo pueden diferenciarse de la disponibilidad común de la revisión. La falta de peso bloquea ES06 y se señala en el perfil, conservando los cálculos independientes.
- HA-28, PC05–08. El cero estructural contradictorio daba ES03 igual a 1. El cálculo conserva la oportunidad determinada, media 2 y cobertura 1/2. Se mantienen los nueve estados FE06 y los pares A/B de FE07, 7 acciones, 135 minutos, tasa 14/3 y exclusiones 2 y 30.
- HA-29, PC09–12. Las dos entradas de B antes aceptadas se rechazan. Se ordenan transiciones por tiempo y se exige salida previa y autorización de reingreso. La duplicación idéntica se consolida. Las revisiones incompatibles reciben INVALID. Solo se probó el reglamento artificial indicado.
- HA-30, PC13–16. El cociente imposible 3/2 se rechaza independientemente de success. Se contrasta también DIS-02 con DIS-01. Se conservan 180 acciones por 90 en la prueba temporal y la magnitud de DE05. Se exige evidencia declarada del denominador y compatibilidad de contexto. No se acredita disponibilidad de proveedores.
- HA-31, PC17–20. Se eliminó la excepción de extremo de CDF. Cuantiles 0, 0, 30, 90. Se conserva la entrada y se registra el residuo racional sin reescalar. Si un residuo admisible produce una varianza negativa dentro de la cota del error de masa se conserva raw_variance y se usa el límite cero. FE13 mantiene media 57 y varianza 801. FE14 conserva 2, 8/3 y −60.

EX07 reconstruyó 320 celdas (112 aplicables, 157 condicionales y 51 no aplicables) y 1.337 comprobaciones por contrato, unidad y evidencia. Ambas salidas coinciden byte a byte con EXP-01. El cambio está en la validación de ejecución. Las relaciones condicionales utilizan acreditación sintética. No equivalen a disponibilidad real. EX08 reprodujo la huella matemática f9ac67e41fe362dc1a956d23aaf4d0bf4ea625a3d24f74f011714ac1de3fc0d4 excluyendo PID.

## Mutaciones e historial

Cinco mutantes en procesos desechables se detectaron por valores incorrectos en PC01, 05, 09, 13 y 17. La quinta mutación devuelve 90 en vez de 30 en p=0,9. mutantes.json identifica cambio y resultado. Se verificó la preservación del archivo base. De las originales se reejecutaron 01 y 02 por validación temporal del marco, 08 por función de rol y 09 por composición de intensidades. Se conservaron 03 (intervalos), 04–05 (dominio y suma de pares), 06 (doble factor), 07 (códigos de permanencia) y 10 (capa comercial), sin cambio del punto de inyección ni de sus operaciones objetivo. previas.json conserva las observaciones originales y agrega replay cuando corresponde.

Los 722 registros de consolidado.json y las huellas de procesos.json se conservan íntegros de EXP-01. El campo origen corresponde a la continuación histórica. Ninguno se reejecutó en EXP-02. No se alteraron los componentes previos ni sus contratos. La integración afectada se ejercitó en PC01–04 y PT30.

## Rendimiento e incidencias

100 jugadores por 20 oportunidades, semilla 1501, CORE integrado con seis estimandos. Un calentamiento por versión y tres repeticiones medidas con perf_counter. EXP-01 mediana 0,224266 s, rango 0,222191–0,225279 s. EXP-02 mediana 0,253791 s, rango 0,249586–0,269615 s. Variación +13,16 %. Igualdad de huellas de entradas y de valores, estados, pares, cobertura, exposición, exclusiones, ESS y ceros estructurales. Se añadió validación y lectura de metadatos. No se aisló su contribución causal. El contraste breve no acredita SLA.

El primer intento sin adjunto quedó bloqueado. Tras recibirlo, el primer arranque aislado del congelador no resolvió preparar. Se corrigió la ruta de importación y se verificó la reproducción idéntica antes de modificar el motor. intento1.json conserva el fallo temporal con peso ausente. Se separó el cálculo sin ese factor y su diagnóstico. La comparación preliminar de PC16 por tipo distinguía 0.5 y la cadena 1/2. El verificador compara exactamente ambas magnitudes con Fraction sin modificar los oráculos. El mismo criterio se aplica a enteros racionales de PT25.

## Reproducción

Para verificar registros ejecutar python -I -B -S verificar.py junto al ZIP. Se comprueban CRC, manifiesto, identidades, estados y expectativas sin importar el motor. Contrastar además la huella externa comunicada.

Para una reejecución utilizar exclusivamente una réplica aislada con los originales y documentos acreditados y destino inexistente. Desde la raíz ejecutar preparar.py desde una ubicación auxiliar. Conservar las copias iniciales de motor, contexto, adaptar, matriz y prueba. Copiar los scripts auxiliares del paquete al nuevo destino. Ejecutar congelar.py desde la raíz añadiendo explícitamente su directorio a sys.path en modo aislado. Ejecutar inicio.py casos.py base y contrastar con inicial.json. Incorporar las cinco copias corregidas del paquete. Ejecutar inicio.py matriz.py, campana.py y cerrar.py sin el argumento zip, todos desde la raíz con Python -I -B -S -X utf8. El registro inicial debe estar disponible para la comparación. Los tiempos y PID variarán. No reproducir sobre las evidencias existentes.
