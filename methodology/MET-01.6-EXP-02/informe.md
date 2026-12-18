# MET-01.6-EXP-02 v1.0.0
Dictamen FAIL por incumplimiento temporal en CA-MCC01, documentado en incidencias.md. Los controles funcionales aprobaron los veinte grupos con 172 variantes y cinco alteraciones aisladas. CA-MCC10 requiere acta externa. Preservar N2 y la calificación experimental anterior.

* HA-32. Se admitían campos vacíos y cambios de contrato. Se valida la fila antes de adaptarla y se filtra la revisión futura por disponibilidad antes del resto. La cobertura y los pesos permanecen estables.
* HA-33. Una rama vacía enmascaraba a las demás. CM-01 conserva 16 y los extremos de CM-02 dan 14 y 16. El mínimo negativo impide emitir.
* HA-34. La versión anterior permitía 1,5 en logit y aceptaba objetivos de jugador. Se bloquean ambos casos y se exige acreditación de fuente y base.
* HA-35. Se pasa de tres a seis resultados con parámetros externos diferenciados del ajuste real conservado en A_reg.json. El control positivo da 16, 15, 56/3, 2, 15 y 191/12 con dispersión 121/48. Se exige prueba para escenarios y referencia pura.
* HA-36. Frente a las sumas -8 y 26 con tercero ajeno, se rechazan dominios y participantes incompatibles. A y B compatibles conservan 26.

Se ejercitaron 18 FC, 24 PT y 8 RG únicos de la interfaz común. Se mantuvieron los resultados del control limpio y dos procesos independientes. Se reejecutaron los cuatro detectores históricos afectados. Se conservaron 205+260+187+70 antecedentes documentales sin nuevas ejecuciones. La matriz de 384 claves conserva las 49 aplicables, 272 condicionales y 63 no aplicables. No equivale a 384 ajustes. El inventario usa etiquetas SHA de rutas relativas y excluye el directorio actual, entradas privadas, caché, transporte y sensibles conforme a pre.py. No se certifican contenidos excluidos.

La comparación es sintética y local. Sin validación predictiva, operativa, comercial ni productiva. No se cierran hallazgos. Auditoría independiente pendiente.