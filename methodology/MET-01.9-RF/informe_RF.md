# MET-01.9-RF — informe experimental v1.0.0

**Dictamen PASS** en el alcance sintético autorizado. Se preservan el PASS experimental de EXP-01, su auditoría PARTIAL y la madurez previa al eventual cierre.

## Contrastación

| Caso | Resultado corregido |
|---|---|
| RF-CT01.1 | T01, ajuste y MP contextual INVALID/ABSTAIN, CM-02 15 conservado |
| RF-CT01.2 | Linaje con encuentro incompatible: INVALID/ABSTAIN |
| RF-CT01.3 | Referencia de descriptor contradictorio: INVALID/ABSTAIN |
| RF-CT01.4 | Referencia de unidad incompatible: INVALID/ABSTAIN |
| RF-CT01.5 | Escenario de rival incompatible y ajuste INVALID/ABSTAIN, MI 5/2 conservado |
| RF-CT02.1 | CT 18 EMIT, MP contextual 18 ABSTAIN con todas las consultas ABSTAIN, MP base EMIT |
| RF-CT02.2 | Decisión probabilística INVALID rechazada con valor nulo, CT y rama base preservados |
| RF-CT02.3 | T01 1/2 EMIT; contraste 1/20, factor 11/10, ajuste 33/2 EMIT y MP contextual EMIT |

Se reproducen las ocho discrepancias en baseline.json sobre EXP-01 intacto. Hay 46 casos correctivos y de frontera conformes. Los 76 casos originales, 15 controles originales de integración y demo real también conformes. Dos mutaciones correctivas se detectan semánticamente; se repiten los cuatro detectores afectados por selección temporal, identidad del par, linaje y decisión. Se conserva el detector histórico original; detectar_historicos_RF adapta exclusivamente la localización del M4 al cambio de expresión, con su expectativa intacta. Los 64 contratos y 49/48 conteos condicionados se conservan.

## Criterios

| Criterio | Estado |
|---|---|
| CF-CT01 | PASS: fuentes, integridad previa, sello, ocho baseline |
| CF-CT02 | PASS: cinco contradicciones anidadas |
| CF-CT03 | PASS: tres casos de decisión/peso y ramas independientes |
| CF-CT04 | PASS: 76/76, 15/15, 2/2 mutaciones nuevas, 4/4 históricas afectadas, demo |
| CF-CT05 | PASS: dos procesos coincidentes, preservación y paquete verificable |

## Implementación e incidencias

Validación común por objeto semántico: campos históricos de fila, relación de pares (incluida colección declarada), referencia por descriptor/scope/escala/convenio, revisión de linaje por objetivo/productor/estimando/efecto y escenario individual por contexto. Los campos opcionales no declarados no se completan artificialmente. Las evidencias futuras se excluyen antes de sus campos dependientes. En selección, el valor de peso cero se proyecta como ausente para evitar imputación y se conserva el registro original íntegro; se comprueban conflictos e identidad antes de excluir su efecto. Las muestras sin masa devuelven NOT_APPLICABLE. Los pares activos mantienen pesos idénticos y alineación histórica. Se preservan las fórmulas y resultados de CT.

Los 39 casos iniciales congelados pasan en intento1_RF. Se sellan aparte siete comprobaciones de frontera para relaciones de colección, alias de versión/productor, decisiones de muestra y estados declarados. intento_frontera conserva seis discrepancias; intento2_RF acredita 46/46 y la reejecución literal 76/76. Ambos procesos finales son idénticos. Las expectativas y comparador históricos permanecen íntegros. La identidad de la salida MP cruda y de la envolvente nueva se contrasta independientemente, incluyendo la igualdad de las probabilidades cuando solo cambia decisión. Se registra la fila inactiva y los pesos/ESS. El diff documenta el cambio focalizado. Portabilidad verificada desde copia extraída.

## Integridad y límites

El ZIP, acta y 74 registros del manifiesto de EXP-01 se verificaron. Se cotejan las dependencias funcionales completas de MET-01.8-RF y el catálogo. Los inventarios antes y después cubren 2.522 archivos preexistentes de methodology sin diferencias; cinco exclusiones generadas/privadas/inaccesibles se documentan y el resto del proyecto queda fuera del inventario de contenido. Se omitió la copia de verificación portátil del paquete. Se conservan documentalmente los 722 antecedentes, sin reejecución. No hubo conexiones externas, instalaciones, consultas StatsHub, Git, modificaciones de knowledge ni transferencia automática.

El alcance es sintético y la verificación de identidades declaradas no acredita campos desconocidos ni la validez causal de supuestos tácticos. Se preservan tolerancias y límites de MP. La auditoría independiente decide el cierre y la madurez. MET-01.10 permanece sin iniciar.
