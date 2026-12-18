# MET-01.7 — Modelización estadística individual
## Conclusión metodológica aprobada
Fecha: 2026-12-18 | Estado: CERRADO en alcance sintético | Madurez: N3.

### Decisión
José Nieves aprobó la continuidad con «Aprobado, procedamos». Se adopta la revisión focalizada MET-01.7-RF como referencia funcional final. Se preservan el PASS experimental original de EXP-01, el PARTIAL de su auditoría y el PARTIAL experimental de RF; la aceptación metodológica de cierre no modifica retrospectivamente estos dictámenes ni las expectativas congeladas.

### Evidencia y salvedades
- EXP-01: 5 modelos individuales, 71/71 casos sintéticos, 64 contratos, 320 relaciones, 22 dependencias, demostración CLI y dos procesos reproducibles. Se conservan las dos incidencias de mutación documentadas.
- RF: R01 identidad y exposición compatible; R02 protección temporal de totales y modelos de origen; R03 base acreditada para proporciones y suficiencia independiente de escenarios. RF-MI01–06 satisfechos; 19/20 controles congelados y 9/9 detectores. En el control adicional GK-06 se esperaba EMIT con cero observaciones válidas pese a mínimo 1: el valor 1/2 con ABSTAIN cumple la política aprobada; con dos observaciones válidas se obtiene 1/2 y EMIT. Se conserva el control fallido sin modificar el oráculo.
- Regresiones: 59/71 entradas históricas literales; 12 carecen de la disponibilidad específica exigida por R02. Serie separada con fechas sintéticas explícitas y mismas expectativas matemáticas: 71/71. No equivale a retrocompatibilidad literal ni autoriza fabricar fechas en datos reales. Ausencia de acreditación temporal activa conserva INCOMPLETE/ABSTAIN según la ruta.
- Se mantienen las expectativas, resultados iniciales, diffs, incidencias y procesos A/B. Huella de EXP-01: 636ce62e5edacde9591627fd070dc2a8b9885ff9fccce4d0eece87bc25ab552c. Los procesos RF empaquetados coinciden byte a byte.
- Se preservan las 722 regresiones históricas documentalmente, sin repetir campañas. La integridad de los paquetes no acredita físicamente el árbol Windows íntegro; inventario EXP-01 de 9.324 archivos, exclusiones históricas 702+4 y excepción MET-01.2 no se convierten en verificación independiente de contenido.

### Alcance funcional cerrado
MI-01 histórico condicionado a aparición; MI-02 intensidad/proyección por exposición; MI-03 contribución colectiva; MI-04 ajustes/regularización; MI-05 combinación y escenarios de participación. RF-MI01–06 cerrados en las rutas y casos acreditados. Se conservan identidades, dominio, política de emisión, corte, estados, dependencias activas, exposiciones y trazabilidad. La dispersión entre medias de escenarios aún no es varianza predictiva.

### Referencias de integridad
| Artefacto | SHA-256 |
|---|---|
| EXP-01 ZIP | 6dadabbf0c1514c8ebfb9cd3ad52634a6e0185b46b7ece4a9e8d2a7560ab6063 |
| Acta EXP-01 | 9db9943574c6e1c4463b1d0e4317e3ccecaf4646c264a9fdd8e4b69f6dca1fca |
| RF ZIP | ba7cfd0bf093bd170699368fbf4fca8a26a96ec74c7ae050de101484d82f97b8 |
| Acta externa RF | 1c959110f6e46bfb9315ca64b449a0c82dba5191b35dca90c42a624be58f6f2a |

Motor canónico final: methodology/MET-01.7-RF/demo/individual.py y dependencias demo/rf/; verificar contra el manifiesto del ZIP RF (41 registros, 42 miembros incluido manifiesto). No utilizar individual.py de EXP-01 como versión final. RF incorpora MET-01.6 final y dependencias históricas.

### Continuidad
MET-01.6 conserva N3. MET-01.7 cierra N3, exclusivamente sintético; no acredita validez empírica, predictiva, comercial, productiva, rentabilidad ni objetivo operativo de 60 minutos. Se autoriza iniciar MET-01.8 con especificación y ejecución unificadas, autonomía correctiva acotada, pruebas de impacto y una entrega consolidada. No editar originales, ni oráculos congelados. SGC suspendida, knowledge/ 0.3.0 intacto, HA-18 diferido a MET-01.12.
