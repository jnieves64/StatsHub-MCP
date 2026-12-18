# MET-01.9 — Contexto táctico cuantitativo
## Conclusión metodológica aprobada
Fecha: 2026-12-18 | Estado: CERRADO en alcance sintético | Madurez: N3.

### Decisión
José Nieves aprobó el dictamen favorable con «Aprobado, sigamos». Se adopta MET-01.9-RF como implementación definitiva de referencia; se preservan el PASS experimental de EXP-01 y el PARTIAL de su auditoría, sin sobrescritura retrospectiva.

### Evidencia determinante
- EXP-01: 76/76 contrastes, 15/15 integraciones, 4/4 mutaciones, 64 contratos y demo; auditoría parcial por acreditaciones anidadas y propagación de decisiones/pesos.
- RF: 8/8 contraejemplos originales, 46/46 casos correctivos/de frontera, 76/76 regresiones originales literales, 15/15 integraciones, 2/2 mutaciones nuevas y 4/4 históricas, 5/5 criterios. Se reprodujeron los 39 casos de preedición sobre EXP-01 y las ejecuciones finales semánticamente; dos procesos empaquetados idénticos byte a byte. Huella de proceso dd74f2ba49d0e5002097fc8d1a7bc4d20a6a7e57683c7c80e1180b33c075938a.
- RF-CT01 cerrado sintéticamente: cinco contradicciones de base histórica, linaje, descriptor, unidad y escenario rechazadas. RF-CT02 cerrado sintéticamente: candidato probabilístico ABSTAIN no elevado, decisión malformada INVALID/ABSTAIN, peso cero inactivo no afecta decisión; conservar información y validar identidad declarada. Comprobaciones adicionales de auditoría con peso cero malformado sin base, contexto histórico compatible, revisión activa ABSTAIN y candidato INCOMPLETE confirmaron barreras.
- ZIP, CRC, manifiesto 86/86, acta, 30/30 archivos funcionales/dependencias intactos respecto a EXP-01, oráculos históricos e instrucción cotejados. Las 2.522 huellas de inventarios concuerdan documentalmente, no acreditan físicamente todo el árbol Windows ni las exclusiones; 722 antecedentes documentales conservados y excepción histórica MET-01.2.

### Referencias
| Artefacto | SHA-256 |
|---|---|
| EXP-01 ZIP | f0866a281f0214cf3e9ae9045832f1801efe05a0ebd3b5130bea2230998a1294 |
| Acta EXP-01 | bd9245f930db9f6a376268f1a9b004106289bc768f86d764d83f102355e5833c |
| RF ZIP | 8d31c5f1cf1a6e54be99eeb2edb10d76e2e291e93abbd581199e835e87810f7b |
| Acta RF | d879a7a057649b99c9ff1a74a7f928fe722522524e29b93dfe061da3b592c558 |

Referencia local: methodology/MET-01.9-RF/demo/contexto_tactico.py, probabilistico.py, individual.py y rf/ acreditados. Cinco capacidades: perfil observable, contraste equipo-rival, escenario individual, ajuste contextual condicionado y puente marginal CT–MP. Demo integrada 15→18 y 5/2→3 bajo hipótesis sintéticas; no demuestra efecto real. Conservar base, contextual, probabilidades, identidades y decisiones independientes.

### Continuidad
Se autoriza MET-01.10 — Dependencia estadística, incremento funcional acotado y auditoría consolidada. MET-01.6–01.9 mantienen N3 exclusivamente sintético; no se acredita independencia conjunta, validez causal/empírica/predictiva/comercial/productiva, calibración, rentabilidad ni límite integral de 60 minutos. HA-18 diferido a .12, SGC suspendida y knowledge/ 0.3.0 intacto.
