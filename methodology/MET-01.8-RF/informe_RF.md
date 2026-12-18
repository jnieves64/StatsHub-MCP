# MET-01.8-RF - informe de experimentacion

**Dictamen tecnico: PASS en el alcance sintetico de la revision focalizada.** Se conserva el PASS original de EXP-01 y el PARTIAL de auditoria independiente. No se modifica la madurez.

## Resultados por -rea

| Contraste | Baseline observado | Resultado corregido |
|---|---|---|
| RF-MP01.1 | P0=1; P1 y CDF incorrectas | P0=0.1353352832366127; P1=0.2706705664732254; CDF1=0.40600584970983805, intervalos contrastados con oraculo NB2 independiente de 220 cifras |
| RF-MP02.1 | CM-02 15, EMIT | INVALID, ABSTAIN |
| RF-MP02.2 | proporcion 1/2, EMIT | INCOMPLETE, ABSTAIN |
| RF-MP02.3 | empirica 5/4, EMIT | INVALID, ABSTAIN |
| RF-MP02.4 | empirica 5/4, EMIT | INVALID, ABSTAIN; control sucesor excluye par futuro malformado y conserva media 5/3, varianza 8/9, masas 2/3 y 1/3 |
| RF-MP03.1 | 189/100, EMIT | 189/100, ABSTAIN en distribucion y consultas |
| RF-MP03.2 | 189/100, EMIT | INVALID, ABSTAIN |
| RF-MP03.3 | 189/100, EMIT | INVALID, ABSTAIN; combinacion colectiva generica acreditada permanece valida |

Se congelaron los ocho casos y controles antes de editar. Los ocho se reprodujeron frente al motor original con sus discrepancias. Los 19 casos RF principales y positivos, 14 sucesores y ocho casos de frontera adicionales resultaron conformes. La comprobacion independiente verifico 66 intervalos de probabilidad, incluidos NB2 de gran dispersion r y colas positivas. Se conservaron los resultados NB2(2,2), mu=0, presupuesto insuficiente y formulas de los cinco modelos. La correccion usa una serie escalada de log1p cuando mu/r es pequeno y evita el redondeo de -xito a 1. No se reemplaza NB2 por Poisson. El margen numerico es conservador para las magnitudes ensayadas; la exactitud para todos los valores posibles no se acredita.

## Regresiones e integracion

62/62 entradas originales se ejecutaron tanto antes como despues. Despues, 52/62 coinciden literalmente con expectativas congeladas. Diez discrepancias son consecuencias de las barreras aprobadas: dos proporciones sin fecha propia y ocho fixtures de participacion con TEAM_MATCH. Se conservaron entradas y expectativas; contraste_literal.json enumera las diez y su sucesor. Los 14 sucesores congelados pasan con las expectativas matematicas historicas, incluido el rechazo de estructuras incompletas. Los controles adicionales verifican representacion equivalente de fechas/unidades, abstencion explicita del productor, no participacion en proporciones, MI condicional real 21/10 y una media cero de componente expresada como cadena. La mezcla MI incondicional real conserva 189/100 y varianza 37449/10000. Los 15 controles historicos de integracion y la CLI real pasan. Se detectaron RF-R01, RF-R02 y RF-R03, ademas de H-M2, H-M3 (sobre sucesor acreditado) y H-M4. H-M1 corresponde a dominio sin cambios y no se repitio. Los 722 antecedentes se conservan por contraste documental acreditado y no se ejecutaron.

## Criterios

| Criterio | Estado | Evidencia |
|---|---|---|
| CF-MP01 | PASS | fuentes_RF, sello_RF, baseline, hashes de dependencias |
| CF-MP02 | PASS | RF-MP01.1, oraculo_NB2, intervalos y detector RF-R01 |
| CF-MP03 | PASS | RF-MP02.1-4, controles de contexto, fecha y escala |
| CF-MP04 | PASS | RF-MP03.1-3, sucesores y controles MI/mezcla generica |
| CF-MP05 | PASS | 62 literales, 14 sucesores, 15 controles de integracion, demo y seis detectores |
| CF-MP06 | PASS | dos procesos coincidentes, inventarios, matriz 320 y verificador independiente |

## Incidencias y preservacion

intento1_RF muestra la primera correccion: los ocho casos obligatorios y sucesores pasan, con las diez incompatibilidades literales esperadas. intento_frontera conserva seis incidencias de representacion/acreditacion descubiertas al ampliar los controles por impacto; intento2_RF las resuelve. intento_MI conserva la incidencia de una media cero expresada como cadena y su resolucion posterior queda en intento3_RF. Los comparadores y expectativas congelados no se modificaron; los ejecutores v2 y v3 anaden entradas separadas con sus sellos. Se conserva el diff focalizado. Los dos resultados finales son identicos byte a byte.

El ZIP, CRC, manifiesto y acta de EXP-01 se comprobaron por completo y se cotejaron sus archivos locales. Se verifico la copia demo/rf e individual.py contra MET-01.7-RF. Se compararon 2.289 archivos protegidos de methodology sin discrepancias; cuatro directorios generados/temporales se excluyeron y registraron. El -rbol ajeno a methodology, incluidos knowledge y respaldos, quedo fuera del inventario de contenido y no se intervino. La excepcion documental historica de MET-01.2 permanece vigente. Se empleo Python local y su biblioteca estandar, sin campanas historicas, benchmarks, instalaciones, red, StatsHub, Git ni transferencias.

El resultado queda sujeto a auditoria independiente. Los hallazgos permanecen pendientes de cierre metodologico. Sin atribucion de validacion empirica, calibracion, rentabilidad, independencia conjunta, produccion ni cumplimiento de limite operativo. MET-01.9 no se inicia.
