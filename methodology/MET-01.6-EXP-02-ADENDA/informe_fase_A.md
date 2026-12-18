# MET-01.6-EXP-02-ADENDA v1.0.0 · Fase A
**Preedición reproducida con salvedades instrumentales.** CA-AD01 queda pendiente de contraste externo y de la decisión de continuidad. Fase B sin autorización. MET-01.6 permanece N2 y HA-32 a HA-36 abiertos. EXP-02 conserva FAIL y EXP-01 su PASS experimental y PARTIAL de auditoría.

## Custodia
La transcripción aportada de MET-01.6-D identifica su procedencia. No se reconstruyeron los valores ausentes del gráfico. Se registran las huellas locales de ambos dictámenes sin afirmar certificación externa de esas huellas. Las actas permanecen fuera del paquete en sus ubicaciones originales. La salvedad de CA-MCC01 se conserva. Los dos manifiestos históricos, CRC, actas, dependencias y bootstrap fueron cotejados. Las referencias uno y dos incluyen el contenido de cada ZIP y las 18 dependencias. Solo se redirigió pre.W en memoria al directorio de la copia. No se editó código histórico ni se parcheó la zona trabajo.

La selección, cambios puntuales, oráculos y plan de impacto están en plan.json, plan_rutas.md y sello.json. Los datos originales de EXP-02 se mantienen en sus tres baseline sin modificar. Las 722 identidades conservadas se vincularon al consolidado de .5 y su adenda. No se ejecutaron campañas históricas ni mediciones. Los 172 casos, 50 regresiones y nueve mutaciones previas son antecedentes. La excepción de siete ausentes del ZIP .2 subsiste. No se acredita por esta vía el contraste externo de los otros seis originales. El inventario local cotejó 9.022 archivos. Se exceptuaron 702 rutas sensibles o de transporte y cuatro entradas restringidas, privadas o de caché.

## EXP-01 intacto
Se contrastaron 22 adversarios con la selección de goles corregida y la variante conjunta adicional. Siete controles separados. Tanto 03.4-1 (OFF-08) como 03.4-0 (OFF-01) dieron 4. La contradicción conjunta 02.4-3 también dio 4. El helper de CM-02 dio 14 para alpha cero e INVALID para alpha dos. La API con marcos vacíos dio NOT_APPLICABLE en ambos. El negativo −1 correspondió a convex. La API de 07.2 devolvió NOT_APPLICABLE. La evaluación sin versión de 11 dio 1,5 y su decisión separada fue EMIT. Resultados por ruta en uno.json.

## EXP-02 intacto
Nueve variantes primarias dentro de 28 entradas con controles y ajuste. AC-01 emitió 3/2. En AC-02a y b el helper aceptó 1/2, pero la salida integrada rechazó ambas configuraciones. AC-03a, b y c emitieron 10. AC-04 produjo TypeError por el escalar. El texto del mensaje depende del punto de iteración y se conserva literal. AC-05 y AC-06 produjeron ValueError por fecha. No hubo salida ni inserción de caché en estos tres casos. Se registraron los tipos, mensajes y pilas relativas, sin traducirlos a estados del motor. Los intentos repetidos de fachada en esos casos no son aciertos de caché.

FC-15 aislado convergió con rango 1, beta 0,6931471805600254, medias próximas a 2 y 4 y gradiente 4,81e-13. El diseño deficiente de PT-MC09 fue INVALID. La API integrada no llamó fit en ninguno. Con eta ausente devolvió INCOMPLETE y ABSTAIN para CM-04 mediante parámetros externos. El control con eta explícito produjo 2. Se registra la ausencia de capacidad integrada. No se implementó la corrección.

## Incidencias del instrumento
El comparador sellado se preserva sin cambios. Su ejecución completa falló en comparar.py línea 29 para FC15 porque esperaba coefficient también en el acierto de caché. Al aislar ambos controles de ajuste falló la línea 40 en externo porque el propio bucle sustituyó el resultado del helper por su primera coordenada antes de comprobar la segunda ruta. El mismo patrón podría afectar joint. No se acredita PASS del comparador sellado. verificarA.py comprueba por separado los cuatro controles con datos crudos ya registrados y las mismas expectativas numéricas. Comprueba explícitamente que la caché devuelve el resultado idéntico sin recalcular y que direct y facade llamaron coefficient. Los otros 24 casos de EXP-02 y los 30 de EXP-01 pasan por el comparador sellado. No se reejecutó ni modificó el motor para corregir las incidencias. Se solicita auditoría de estas salvedades.

## Verificación
Desde la raíz original, conservar las copias, fuentes y paquete. El verificador independiente no importa los motores.

    .\methodology\MET-01.2\.venv\Scripts\python.exe -I -B -S -X utf8 .\methodology\MET-01.6-EXP-02-ADENDA\lanzar.py verificarA.py

La preacta acredita la integridad del paquete y describe las salvedades. No certifica retrospectivamente la cronología de EXP-02. Detención obligatoria sin iniciar fase B ni MET-01.7.