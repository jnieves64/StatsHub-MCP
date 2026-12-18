# MET-01.10-RF — informe experimental v1.0.0

**Dictamen PASS en el alcance sintético de la revisión focalizada.** Se preservan el PASS experimental de EXP-01, el PARTIAL de su auditoría y la madurez previa.

## Contrastes

| Caso | Baseline | Corrección |
|---|---|---|
| RF-MD01.1 | AND=OR=condicional=1, EMIT con suma fija imposible | INVALID/ABSTAIN, valor nulo y marginales conservados |
| RF-MD02.1 | 3/8,7/8,3/4 EMIT con encuentro ajeno de relación | INVALID/ABSTAIN |
| RF-MD02.2 | 1/2,3/4,1 EMIT con muestra de contexto ajeno | INVALID/ABSTAIN |
| RF-MD02.3 | 3/8,7/8,3/4 EMIT con política contradictoria | INVALID/ABSTAIN |
| RF-MD03.1 | Igualdad empírica aceptada con estimandos distintos | INVALID/ABSTAIN |
| RF-MD03.2 | Jerarquía acepta hija externa conditional | INVALID/ABSTAIN |

Los seis casos se reproducen sobre el original, se congelan sus expectativas antes de editar y las seis salidas finales conservan idénticos los marginales independientes del baseline. Los 35 casos correctivos y de frontera resultan conformes. Los controles positivos restituyen cada acreditación, la suma fija compatible, las probabilidades de la jerarquía 3/16,143/256,175/256,143/175 y cero prohibido, así como las marginales separadas no requeridas. Se prueban masas reflejadas incompatibles, soporte unbounded, límites de recursos, soporte finito grande con contradicción probada, restricciones simultáneas de identidad/subconjunto, disponibilidad futura y malformada, contexto declarado y abstención.

## Implementación

R01 valida la suma de medias y límites del soporte autenticado; una masa positiva fuera de la suma fija es incompatible. Para soporte finito compara exactamente la reflexión de masas respecto a c y aplica las restricciones conjuntas adicionales. Si no puede certificar dentro del presupuesto, INCOMPLETE. La validación de factibilidad se añade antes de la ruta de cotas; no modifica las fórmulas ni inventa una distribución conjunta.

R02 centraliza pair_context/pair_proof y activa la comprobación también para relación, muestra y política. Los metadatos opcionales declarados se contrastan con el objetivo o lado del par correspondiente; las disponibilidades propias se verifican antes de campos dependientes. Se preserva la identidad de filas históricas y las decisiones ABSTAIN de acreditaciones explícitas de par. Los fixtures mínimos mantienen sus condiciones.

R03 valida identidad y estimando de cada marginal requerido antes de cotejar leyes. Si falta acreditación activa, INCOMPLETE; contradicción explícita INVALID. Las marginales externas opcionales permanecen separadas y no bloquean la ruta propia de la ley empírica o jerárquica.

## Regresiones, mutaciones e integración

Los 65 resultados históricos completos coinciden semánticamente y se comparan por hash individual contra proceso_A.json original. Se conservan 60 resultados conformes y las cinco discrepancias instrumentales originales por alias mutable, con sus sucesores aprobados. No hubo degradaciones de casos válidos. Los 14 controles de integración pasan; la demo muestra padre contextual 18, hijo 6 y PMF 72e^-18, además de las demás rutas. Se detectan M-RF1, M-RF2 y M-RF3, así como los cuatro detectores históricos. M1 comprueba independencia y acreditación de candidato afectadas por la barrera común; M2 continúa protegiendo filas históricas; M3 protege restricciones conjuntas que son reutilizadas para sumar masas reflejadas; M4 verifica la decisión bajo la política corregida. Los puntos de inyección históricos originales no requirieron adaptación. Las dos proyecciones completas son idénticas.

| Criterio | Estado |
|---|---|
| CA-RF01 | PASS: fuentes, sello y seis baseline |
| CA-RF02 | PASS: seis adversarios y 35 casos correctivos/frontera |
| CA-RF03 | PASS: 65 regresiones idénticas, 14 integraciones y 7 detectores |
| CA-RF04 | PASS: API directa, fachada/caché y dos procesos |
| CA-RF05 | PASS: inventario, manifiesto, ZIP, demo y acta |

## Incidencias y preservación

intento1_RF acredita 27/27. Los controles de frontera suplementarios se congelaron antes de modificar sus rutas; intento_frontera conserva cinco discrepancias contextuales y de decisión, resueltas en intento2_RF. Se selló el control adicional de soporte grande: intento_soporte acredita la abstención previa por presupuesto donde había contradicción demostrable, y la corrección prioriza el límite conocido y devuelve INVALID en intento3_RF. Los 65 casos se reejecutaron durante la reparación transversal y finalmente en cada proceso, conservando todos los resultados. No se modificaron expectativas ni comparadores congelados. Se incluye diff focalizado.

El ZIP original, 81 registros de manifiesto, acta, catálogo, reglas RIM, fuentes y módulos de MET-01.9-RF se contrastaron. Los 2.763 archivos preexistentes en methodology se verificaron sin diferencias, con cinco exclusiones de directorios generados/privados/inaccesibles. El resto del proyecto quedó fuera del inventario de contenido; knowledge y SGC no se intervinieron. La copia portátil extraída se ejecutó con JSON idéntico y se omitió del paquete redundante. Se preservan documentalmente los 722 antecedentes. Python local y biblioteca estándar, sin red, instalaciones, Git, StatsHub ni transferencias automáticas.

El alcance se limita a las condiciones sintéticas ensayadas; la factibilidad de soporte y las acreditaciones no certifican independencia real, validez empírica/predictiva o precisión universal. El cierre corresponde a auditoría independiente. MET-01.11 permanece sin iniciar.
