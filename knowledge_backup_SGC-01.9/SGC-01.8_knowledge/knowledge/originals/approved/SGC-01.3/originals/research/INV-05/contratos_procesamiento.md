# Contratos de procesamiento reproducible

Motor local sin acceso al proveedor, a secretos ni a la red. Los nombres son interfaces de diseño. Un resultado debe poder atribuirse a una instantánea, un corte y una definición de cálculo concreta dentro del periodo permitido.

| Operación | Entradas mínimas | Salida y condición de fallo |
|---|---|---|
| Normalizar | Referencia íntegra, contrato de fuente, versión de mapeo y unidad | Observaciones por grano y rechazos con ruta de campo. Bloquear esquema incompatible. |
| Congelar | Ámbito, revisiones disponibles, corte de hechos y corte de conocimiento | Manifiesto con referencias y huella ordenada. No admitir revisiones ambiguas. |
| Seleccionar | Manifiesto, sujeto, conjunto histórico y predicados versionados | IDs incluidos, excluidos e indeterminados por motivo. Registrar orden y desempate. |
| Calcular | Muestra, definición, unidad, tratamiento de faltantes y precisión | Valor o estado sin estimación, numerador, denominador, cobertura y advertencias. |
| Evaluar distribución | Muestra elegible y método declarado | Tabla de frecuencias, distribución empírica o cuantiles con método, empates y tamaño. |
| Emitir | Valores, cobertura, permisos de salida y estado de ejecución | Artefacto local versionado y manifiesto, o bloqueo explícito. |

## Selección temporal

Distinguir dos preguntas. Una descripción retrospectiva con información actual puede usar revisiones posteriores solo si se pide y se etiqueta expresamente. Un análisis histórico a fecha de corte exige simultáneamente que el hecho elegible haya ocurrido y que esa revisión fuese conocida en el corte. Seleccionar la última revisión elegible por clave, sin consultar directamente la vista vigente. Documentar si los extremos del intervalo son abiertos o cerrados.

Si no existe prueba anterior de disponibilidad, usar la primera captura local como momento conservador de conocimiento. Si ocurrió después del corte, excluir esa revisión del análisis histórico aunque el partido sea anterior. Ejemplo hipotético con fechas UTC, hecho el día 1, revisión inicial capturada el 2 y corrección el 5. Para un corte al final del día 3 solo la revisión inicial es elegible. Si solo existe la corrección, registrar falta de evidencia temporal.

## Muestra y estadísticos

La especificación debe declarar unidad de análisis, historial solicitado, edición y filtros, localía, rival, titularidad, posición efectiva, minutos, inclusión de periodos y tratamiento de indefinidos. Para un mismo jugador no duplicar partidos al unir posiciones o componentes de alineación. Las medidas de equipo se calculan desde el grano colectivo salvo derivación explícitamente aprobada. Seleccionar los últimos N exige definir si se filtra antes o después de truncar y cómo resolver empates.

- Admitir como opciones conteo, media, mediana, dispersión, extremos y cuantiles. Registrar fórmula, ponderación, divisor de varianza, método de cuantiles y redondeo. Sin método necesario no producir un valor arbitrario.
- Frecuencia empírica de una condición definida por el usuario igual al número de casos verdaderos dividido por casos evaluables. Reportar ambos, indeterminados y exclusiones. Un denominador cero produce estado no calculable. No confundir porcentaje de participantes con porcentaje de partidos.
- Conservar por filtro y métrica tamaños solicitados, disponibles, elegibles, válidos, cero, nulos, ausentes, inválidos y descartados. Mantener razones sin contar dos veces exclusiones superpuestas. Cero sí entra en el denominador cuando es un valor válido.
- Separar cobertura de suficiencia estadística. No hay umbral de muestra predeterminado. Sin un criterio aprobado, consignar suficiencia no evaluada. No derivar predicciones ni recomendaciones.

## Reproducibilidad y operación incremental

La identidad del cálculo incluye versión de código y entorno, reglas, filtros, manifiesto, política de corte y parámetros numéricos. Ordenar establemente para repetir el resultado, conservar precisión y comparar salidas con tolerancia declarada. Si el permiso de conservación vence, registrar la limitación de reproducción cuando esté autorizado.

Proponer cálculo posterior como referencia inicial. Congelar una instantánea al finalizar o interrumpir la extracción facilita auditoría y repetición, aunque concentra trabajo al final. El modo incremental puede reducir esa cola y competir por CPU, memoria y disco. Debe aplicar una sola vez cada revisión por identidad de cálculo, retirar aportes sustituidos o recalcular grupos afectados, invalidar ventanas históricas y verificar equivalencia final frente al modo posterior. Un acumulador de medias no basta para reconstruir cuantiles exactos.

Medir con las mismas entradas y orden permutado tiempos de lectura, parseo, validación, selección, uniones, agregación, corrección, guardado y exportación, memoria máxima, tamaño de temporales, esperas SQLite, atraso del último lote, rendimiento por grano y discrepancias tras reinicio. Antes de adoptar el modo incremental exigir equivalencia de muestras, conteos, faltantes y resultados según precisión declarada.
