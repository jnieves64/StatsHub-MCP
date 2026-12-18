# MET-01.10-EXP-01 v1.0.0

**Dictamen experimental PASS en el alcance sintético probado, con incidencia instrumental documentada.** Cuatro rutas bivariadas invocables, API/fachada y demo portátil real.

## Resultados

Los trece grupos obligatorios se contrastaron. Se ejecutaron 65 entradas congeladas: 60 conformes y cinco discrepancias literales debidas a un alias mutable de la construcción inicial de fixtures. FD-11.bypass_subset, FD-11.future, FD-11.period, FD-11.unaccredited y FD-12.bad_queries compartían un objetivo que había sido modificado a EXP-01. El motor devolvió correctamente NOT_APPLICABLE para ese dominio. Se conservan las cinco entradas, expectativas y salidas originales. Se sellaron sucesores separados con los objetivos de conteo previstos y las mismas expectativas matemáticas y de estado; todos resultaron conformes. Se añadió también sucesor del control de política, cuya primera entrada contaminada daba abstención por dominio. La incidencia se conserva en incidencias_fixtures.json. El conjunto evaluable con las entradas previstas satisface los 13 grupos. No se atribuye PASS literal a las cinco discrepancias.

| Grupo | Resultado en el caso metodológico previsto |
|---|---|
| FD-01 | Cotas AND [1/4,1/2], OR [3/4,1], condicional [1/2,1]; abstención puntual, fronteras |
| FD-02 | Subconjunto e identidad; contradicción de marginales |
| FD-03 | Masa conjunta exacta, momentos, Pearson, ESS 8/3 |
| FD-04 | Emparejamiento por identidad, futuro, duplicados, pesos, cobertura y varianza cero |
| FD-05 | Suma disjunta, media 11/2 y varianza 11/4 |
| FD-06 | Producto autorizado 3/8, ausencia de hipótesis, restricciones, abstención |
| FD-07 | Convolución 3/8,1/2,1/8, presupuesto |
| FD-08 | Jerarquía binomial y fronteras p=0,1, X=0 |
| FD-09 | Poisson/NB2, momentos y probabilidad, cota de cola independiente |
| FD-10 | Igual media no implica misma ley; igualdad empírica externa contrastada |
| FD-11 | Dominio, TER-02, fuente futura, escenarios/periodo, CT efectivo |
| FD-12 | Caché, orientación, consultas inválidas |
| FD-13 | Ejecución CM/CT/MI/MP real y demostración portátil |

14 controles de integración, 4 mutaciones semánticas detectadas. La demo incluye CM base 15, CT 18 y MP Poisson auténtico, con hija 6 y consulta 72e^-18. La masa Y>X es cero en la jerarquía. El ejemplo empírico H0–H2 registra frecuencia conjunta 1/2; cotas [1/4,1/2] y producto 3/8 bajo autorización explícita sobre el mismo par. Se verifica el MI real 5/2 como marginal y la abstención puntual ante cotas. La matriz identifica 64 contratos, 49 conteos de equipo y 48 de jugador condicionales. El registro de relaciones aplica RIM-06–08 y partición autorizada; RIM-09 fuera del alcance bivariado, RIM-14/15 diagnósticas.

| Criterio | Estado |
|---|---|
| CA-MD01 | PASS, fuentes, sello, dominio e identidad; sucesores de la incidencia de fixtures verificados |
| CA-MD02 | PASS, cotas, restricciones, independencia explícita |
| CA-MD03 | PASS, emparejamiento, asociación, disyunción, igualdad externa |
| CA-MD04 | PASS, producto, jerarquía, precisión y presupuesto |
| CA-MD05 | PASS, API, integración, caché, 4/4 mutaciones y demo |
| CA-MD06 | PASS, dos procesos, preservación, manifiesto y acta |

## Incidencias, precisión y preservación

intento1 conserva las cinco discrepancias iniciales (44/49). Los sucesores y fronteras se sellaron por separado, después del diagnóstico del alias, antes de las correcciones posteriores. intento2–5 conservan las pruebas y ampliaciones de impacto. El comparador y las expectativas originales se mantuvieron intactos. motor.diff documenta la incorporación del fichero final nuevo; los intentos registran resultados intermedios. Se aplicaron mejoras de presupuesto, consulta marginal, preservación de marginal independiente, exclusiones pareadas y contraste numérico real de MP. La demostración se reprodujo desde una copia extraída, con JSON idéntico.

Las leyes finitas y pares usan Fraction; las consultas unbounded usan la evaluación MP RF con presupuesto compartido y cotas de error. La jerarquía acumula masa y cota superior de cola sin normalizar. El intervalo estructural no se interpreta como error numérico. El conjunto de referencia acredita los casos ensayados, no una certificación formal de precisión para todas las magnitudes posibles.

ZIP RF-01.9, acta, manifiesto y todas las dependencias locales coinciden. Catálogo y reglas RIM-01.2 corresponden a sus huellas; se conserva la excepción documental histórica de .2. Inventario de 2.643 archivos preexistentes de methodology sin discrepancias, cinco exclusiones registradas. El resto del proyecto y knowledge no fueron intervenidos, fuera de ese inventario de contenido. 722 antecedentes conservados documentalmente. Únicamente Python local y biblioteca estándar, sin red, instalaciones, StatsHub, Git, datos reales ni sincronización.

El cierre N3 corresponde a auditoría independiente. Se mantienen las limitaciones sintéticas, sin acreditación de independencia real, validez empírica, calibración, causalidad o preparación productiva. MET-01.11 permanece sin iniciar.
