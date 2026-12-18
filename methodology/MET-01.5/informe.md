# MET-01.5-EXP-01 v1.0.0

Dictamen BLOCKED por la incompatibilidad de ejecución en el apartado 7. Se mantiene N2. HA-10 sigue abierto hasta auditoría.

## Alcance y método

Se verificaron la especificación y el protocolo de 97.110 y 14.259 bytes. entorno.json contiene las huellas, sistema y versión del intérprete. Los contratos 1.0, el perfil CORE y el muestreo EXP-02 se cargaron de copias de los componentes históricos. Se auditaron los manifiestos, sus miembros y ZIP raíz en las cinco investigaciones de antes.json. Las rutas son relativas a methodology. No se acredita ningún otro archivo. Los dos documentos de MET-01.4 en Downloads también son verificados por el cargador anterior.

Se congelaron plan, entradas, respuestas manuales y traza antes del motor. EP sigue el mapa inicial de la especificación. PE, IM y CD se enlazan a pruebas individuales. El verificador compara fracciones exactamente, usa tolerancias de 1e-12 para la raíz y comprueba los resultados registrados. El protocolo prescribe artificialidad y no autoriza inferencias empíricas.

## Resultados

16 FE, 30 PT, 8 EX y 10 mutaciones detectadas en procesos independientes por contraste del resultado de la prueba objetivo. Los datos de entrada concretos se encuentran en fixtures.json y en las construcciones sintéticas de prueba.py. Las reproducciones B y C conservan el perfil y los resultados completos. En EX08 se comprueba también el cambio del contrato y periodo en la configuración serializada. El adaptador utiliza el eje MATCH y pesos genéricos explícitos de MET-01.4. La integración operativa se ejercitó con conteos individuales y perfil CORE. Las demás naturalezas se contrastan en el validador contractual. No se validan todos los cruces de escenarios, unidades o reglas de competición.

FE05 produjo 9, 3, 9/4, 22/3, 27/5 y 32/5. FE07 retuvo A y B con 7 acciones y 135 minutos, tasa 14/3 y cobertura 1/2. Dos acciones sin tiempo acreditado y 30 minutos sin producción conocida permanecen diagnosticados. FE06 cubrió los nueve estados. La estructura original se conserva en el diagnóstico, con cero derivado por no participación solo en ES03. Sin epsilon ni imputación temporal. La simulación comercial es artificial. La mezcla produjo 57 minutos y varianza 801. FE14 dio 2 frente a 8/3.

320 relaciones, 112 aplicables, 157 condicionadas y 51 inaplicables. 1337 comprobaciones por unidad y evidencia, con variantes repetidas de una celda. DE05 conserva el valor. Para DE02–04 se exige acreditación sintética de relación y ámbito. Las condiciones son entradas declaradas y no acreditan por sí mismas la existencia de datos de proveedores. Los resultados funcionales contrastan el comportamiento de ejecución dada la clasificación. La pertinencia de cada clasificación queda para auditoría.

## Regresiones

El apartado 7 exige ejecutar los 652 subcasos y prohíbe repetir mutaciones y benchmarks masivos salvo defecto. Sin excepción autorizada, parciales.py detiene cada suite antes de entrar en mutaciones y captura los resultados reales en memoria. Se ejecutaron 197, 236 y 137 casos respectivamente. Quedan NOT_RUN EX-M06 y PT-M20 (8), EX-D06, EX-D08, PT-D30 y EX-D07 (24), EX-D12 a EX-D16 y PT-D60 (50). Los controles de consolidación históricos requieren salidas completas, hashes o cierres de las suites. Se ejecutaron aparte 40 PT, 10 EX y 20 PC de MET-01.4-EXP-02. Las cifras históricas solo se usaron para reconciliar el alcance. CA-EP14 queda BLOCKED.

## Rendimiento

Semilla 1501. Un calentamiento por combinación y tres tiempos con perf_counter, excluida preparación. Para 100 × 20, mediana básica 0,00873 s (0,00867–0,00906) e integrada 0,21294 s (0,20922–0,21351). Para 500 × 50, básica 0,09218 s (0,09160–0,09268) e integrada 5,35001 s (2,28003–5,71365). El modo integrado añade selección, validación, perfil, serialización canónica e identidades. La dispersión de la carga mayor limita extrapolaciones. Los seis valores coincidieron entre modos. No se midió memoria ni se evaluó un SLA.

## Incidencias

Se corrigió la lectura del identificador individual EP-03.07 antes de congelar. El primer arranque independiente de mutar.py no resolvió pre bajo aislamiento. Se usó inicio.py. Una carpeta temporal de acceso denegado quedó excluida del paquete y se pasó a copias transitorias en memoria. El primer mutante 04 provocó división por cero por cambiar solo el estado. Se descartó ese intento, se propagó el minuto artificial al cálculo mutante y se verificó la diferencia semántica. MUT06 inyecta también el factor temporal. Los cambios exactos están en mutar.py. Ninguna incidencia de infraestructura se contabilizó como detección. No se modificaron las expectativas.

Revisar el apartado 7 antes del dictamen integral de MET-01.5-D. Sin cierre de HA-10 ni promoción a N3.
