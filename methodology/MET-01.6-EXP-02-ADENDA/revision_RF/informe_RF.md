# MET-01.6 · Revisión focalizada de la adenda
Se preserva el dictamen PARTIAL de fase B, la aprobación con salvedades de CA-AD01 y el FAIL histórico de EXP-02. Se trabajó en una copia de fase B sin cambios en archivos anteriores. Dictamen técnico favorable limitado a los contrastes sintéticos reproducidos, condicionado a la verificación externa del contenedor.

## Contrastes
|Caso|Antes|Después|
|---|---|---|
|RF-01|Escenarios de proporción emitían 2|INVALID|
|RF-02|Sin base se emitía 1/4|INCOMPLETE|
|RF-03|Con tres contradicciones se emitía aproximadamente 2|INVALID|
|RF-04|TypeError por escalar|INVALID|
|RF-05|ValueError al leer la fecha|INVALID|

Las cinco respuestas corregidas tienen valor nulo y ABSTAIN. En P1.json y P2.json cada ID conserva direct, facade, cache y la llamada auxiliar si procede. base.json conserva resultados y excepciones antes de modificar la copia.

* R01. colectivo.checked_output centraliza la comprobación final del dominio y el bloqueo contractual para candidatos y salidas auxiliares. Se contrastan también los componentes activos de una mezcla para evitar que un promedio válido encubra una proporción imposible. Permanecen válidos 0, 1 y la mezcla 1/4 con base.
* R02. ajuste.integrated comprueba la identidad declarada y la estructura del vector antes de acceder a sus elementos. Las contradicciones se rechazan antes de fit. Se conservan el esquema histórico sin campos opcionales, el optimizador y los diagnósticos del control FC15. El control compatible explícito produce aproximadamente 2.
* R03. colectivo.accreditation_time valida por separado la fecha de la transferencia y la de la prueba antes de compararlas con el corte. Los tipos y fechas malformados devuelven INVALID. Ausencia y disponibilidad posterior mantienen INCOMPLETE. El control al corte da 10 sin cambiar los seis candidatos.

## Evidencia e incidencias
42 entradas en total, incluidos los cinco principales. Las 28 rutas de fase B se cotejan con sus resultados previos y se añaden 33 variantes auxiliares PC sin duplicarlas. Se detectaron cinco reintroducciones focalizadas y seis mutantes previos afectados. Los abortos inducidos solo se aceptaron con tipo y ruta esperados. No se repitieron las 722 regresiones históricas, otros controles sin impacto ni mediciones.

El primer intento posterior a la edición produjo A.json y falló durante la comparación de RF-01 en el valor de CM-01 al comparar Fraction con la cadena racional almacenada en B. Se conservan el instrumento inicial, el oráculo y la salida. ensayar_v2.py aplica la serialización canónica a los datos antes de contrastarlos, sin alterar criterios ni valores. A.json, P1.json y P2.json son idénticos byte a byte. Las huellas de repetición incluyen también las regresiones y excluyen datos de proceso. Las rutas de caché solo exigen recuperación idéntica sin recálculo.

Se cotejaron 9.022 archivos del inventario del proyecto y por separado las referencias de la adenda y los originales de B. Exclusiones por privacidad, transporte y cachés sin certificación de contenido. No hay afirmación de validez empírica, predictiva o productiva. N2, hallazgos abiertos y decisión reservada a auditoría independiente.