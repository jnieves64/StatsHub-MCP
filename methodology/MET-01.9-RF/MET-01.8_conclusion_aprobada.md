# MET-01.8 — Modelos probabilísticos y de conteo
## Conclusión metodológica aprobada
Fecha: 2026-12-18 | Estado: CERRADO en alcance sintético | Madurez: N3.

### Decisión
José Nieves aprobó el dictamen favorable de cierre mediante «Aprobado, sigamos». Se adopta MET-01.8-RF como implementación definitiva de referencia. Se conservan el PASS experimental original de EXP-01 y el PARTIAL de su auditoría, sin sobrescritura retrospectiva.

### Evidencia determinante
- EXP-01: 62/62 contrastes matemáticos, 15/15 integraciones, 4/4 mutaciones, 320 relaciones, cinco modelos invocables y demo. Su auditoría identificó tres áreas de corrección.
- RF: 8/8 contraejemplos principales, 19/19 casos y controles correctivos, 14/14 sucesores, 8/8 fronteras, 66/66 intervalos de probabilidad, 15/15 integraciones, 6/6 mutaciones (3 nuevas y 3 históricas afectadas), 6/6 criterios. Se reprodujeron semánticamente los 95 casos de baseline y la ejecución final; dos procesos empaquetados idénticos byte a byte. Huella de proceso: 1e91d4c8f80ecff43efdadc3a76b5f4b678e30f0b958f05f2b9ad7041879cead.
- 52/62 regresiones directas literales preservadas. Diez discrepancias justificadas: dos bases de proporción sin disponibilidad propia y ocho escenarios individuales definidos sobre TEAM_MATCH. Los 14 sucesores conservaron las expectativas matemáticas originales y pasan con contratos acreditados. No equivale a retrocompatibilidad literal ni permite inventar fechas.
- RF-MP01: NB2(2,1e100) P0≈0.1353352832366127 en lugar de 1; comparaciones independientes adicionales (9 parámetros, 27 consultas) dentro de cotas declaradas con referencia Decimal de 400 cifras. RF-MP02: identidad/inicio, escalas y temporalidad de bases y filas empíricas. RF-MP03: estado/decisión, estimando y escala de componentes activos, cero estructural restringido a unidad autorizada. Cierre sintético de los tres hallazgos.
- ZIP, CRC, manifiesto 89/89, acta externa y 27/27 archivos funcionales/dependencias no modificados respecto de EXP-01 contrastados. Los inventarios RF de 2.289 archivos concuerdan documentalmente; no se acredita físicamente todo el árbol Windows ni las exclusiones. Se conservan 722 antecedentes documentales y excepción histórica MET-01.2.

### Artefactos de referencia
| Artefacto | SHA-256 |
|---|---|
| EXP-01 ZIP | 174e693fb296f29c316fd9151acb5908e4f2164d982107c90513f3e10f39f2ba |
| Acta EXP-01 | 0e2bb45e9f038df1a3053923818e1ae968ec1692d28da0b834f0eef0831f3f63 |
| RF ZIP | 6de7e204b856b31e8ef722aa2bae9f0c285d71ecbdd2285f1fde86e4812b6cdb |
| Acta RF | 6b7be4e393d34dbb0cfeecb4b21c95e54f10064b4b155cbe580b7be484655478 |

Referencia local: methodology/MET-01.8-RF/demo/probabilistico.py y dependencias demo/individual.py y demo/rf/ verificadas. No sustituir por EXP-01. Cinco candidatos marginales MP-01–05, API directa y fachada, consulta de masa, acumulada, supervivencia, intervalos y tablas, precisión explícita, estados y abstención. Preservar supuestos/estimandos y no atribuir independencia conjunta a distribuciones marginales.

### Continuidad
Se autoriza iniciar MET-01.9 (contexto táctico cuantitativo) con metodología incremental basada en riesgo, integración real, autonomía correctiva acotada y una entrega consolidada. N3 exclusivamente sintético, no acredita N4 empírico, N5 operativo, N6 producción, calibración, rentabilidad, garantía universal de precisión ni objetivo integral de 60 minutos. MET-01.6 y 01.7 conservan N3; HA-18 diferido a .12, SGC suspendida y knowledge/ 0.3.0 intacto.
