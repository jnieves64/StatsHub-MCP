# MET-01.9-EXP-01 v1.0.0

**Dictamen experimental PASS** en el alcance sintético probado. El módulo CT implementa cinco capacidades, una API directa, fachada y demostración CLI integrada con CM/MI/MP finales.

| Grupo | Resultado |
|---|---|
| FT-01 | 4/4, posesión y dominio |
| FT-02 | 5/5, razón de sumas y denominadores |
| FT-03 | 6/6, intensidad relativa y relaciones acreditadas |
| FT-04 | 11/11, identidad, revisión, cronología y pares |
| FT-05 | 4/4, contraste y orientación |
| FT-06 | 8/8, hipótesis de rol y escenario |
| FT-07 | 12/12, factores, dominio, referencia y límites |
| FT-08 | 12/12, linaje, ajuste MI y abstención |
| FT-09 | 5/5, aplicabilidad y límites |
| FT-10 | 5/5, MP real y consultas de probabilidad |
| FT-11 | 4/4, conservación de base y entradas |
| FT-12 | PASS, demostración ejecutada desde copia extraída, resultado idéntico |

76/76 casos matemáticos y funcionales, 15/15 controles de integración y caché, 4/4 mutaciones aisladas. Los controles de integración verifican CM-02, MI proyección y MP01/02 reales, identidad de ajustes, sensibilidad, cache y abstención. La matriz de 64 contratos identifica 49 conteos de equipo y 48 de jugador condicionales, no pruebas individuales de todas las relaciones.

CM-02 base 15, T01 equipo 11/20 y rival 9/20, contraste 1/10, beta 2, factor 6/5, ajuste 18. MI real proyección 5/2, factor individual acreditado 6/5, resultado 3. MP-01(3) P0=e^-3 y supervivencia >=2 = 1-4e^-3. MP-02(18,2) P0=1/100, P1=9/500, varianza 180. Oráculos de probabilidad se verificaron contra error declarado. Una solicitud de NB2 contextual sin r conserva el ajuste 18 y la probabilidad base, se abstiene en la rama contextual.

M1 incluye revisión futura, M2 omite correspondencia temporal del par, M3 permite duplicar exposición y M4 eleva abstención. Los cuatro detectores producen discrepancias semánticas. Se ejecutaron exclusivamente las rutas afectadas y se conservaron documentalmente los 722 antecedentes.

| Criterio | Estado |
|---|---|
| CA-CT01 | PASS, fuentes, sello, selección y matriz |
| CA-CT02 | PASS, perfiles y contrastes |
| CA-CT03 | PASS, rol, escenarios, ajuste y linaje |
| CA-CT04 | PASS, integración probabilística y estados |
| CA-CT05 | PASS, API, caché, mutaciones y demo portátil |
| CA-CT06 | PASS, dos procesos idénticos e integridad |

## Incidencias y trazabilidad

El sello inicial cubre 64 casos y comparadores independientes antes de implementar. intento1 conserva cuatro rechazos por metadatos ausentes clasificados inicialmente INVALID. Se congelaron nueve controles adicionales de impacto, y intento_impacto conserva siete discrepancias totales. intento2 acredita 73/73. Tres controles suplementarios de límites se sellaron separadamente antes del ajuste de esa ruta; intento_limites conserva dos discrepancias. intento3 acredita 76/76. Se completó la identidad del puente CT con los campos de objetivo y se reprodujeron todas las pruebas en los dos procesos finales. Se conservan las versiones de los ejecutores, los resultados de cada intento y el diff de incorporación del módulo. El diff contiene el código final nuevo; las incidencias y resultados documentan los cambios intermedios.

El primer intento de extracción portátil encontró un directorio temporal con acceso denegado en Windows. Se utilizó un nuevo directorio explícito aislado y se verificó la ejecución byte a byte. El directorio inaccesible y las copias de comprobación de portabilidad quedan excluidos del paquete. No se atribuye verificación a su contenido.

El ZIP de referencia MET-01.8-RF, 89 registros de manifiesto, acta, catálogo y dependencias copiadas coinciden con sus huellas. Los inventarios de 2.381 archivos preexistentes dentro de methodology coinciden; cuatro directorios generados, privados o inaccesibles quedan excluidos. El resto del árbol del proyecto quedó fuera del inventario de contenido; knowledge, respaldos y SGC no se intervinieron. Se mantiene la excepción histórica MET-01.2. Python local, biblioteca estándar, datos sintéticos, sin red, instalaciones, consultas StatsHub, autenticaciones, Git ni transferencias.

## Limitaciones

El alcance se circunscribe a los descriptores y supuestos acreditados del protocolo. La huella de linaje incorpora el estimando, dependencias CM/MI, etiquetas y revisión explícita; efectos no enumerables de filtros o modelos requieren acreditación adicional, y se aplica abstención cuando falta dicha evidencia. El procedimiento evita equivalencias demostradas, pero no certifica independencia causal ni descubre semánticas ocultas en declaraciones de origen. La integración MP conserva el comportamiento y tolerancias del motor RF, incluidos límites de soporte y presupuesto. No acredita calibración, rendimiento integral, suficiencia empírica, causalidad, rentabilidad o preparación para producción. La evaluación metodológica definitiva corresponde a la auditoría independiente. MET-01.10 permanece sin iniciar.
