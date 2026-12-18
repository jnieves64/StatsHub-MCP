# MET-01.6 — Modelización estadística colectiva
## Conclusión metodológica aprobada
Fecha: 2026-12-17 | Estado: CERRADO en alcance sintético | Madurez: N3.

### Decisión
José Nieves aprobó el dictamen de cierre y la continuidad mediante «Listo, por favor procedamos con esta nueva metodología de desarrollo», en respuesta a la propuesta expresa de cerrar MET-01.6 en N3 e iniciar MET-01.7. Se adopta como referencia final la copia de EXP-02-ADENDA con revisión RF. No se sobrescriben decisiones, registros, paquetes ni actas anteriores.

### Evidencia determinante
- EXP-01: PASS experimental original; auditoría MET-01.6-D PARTIAL; 50 pruebas y ocho mutaciones reproducidas.
- EXP-02: FAIL experimental histórico por CA-MCC01; auditoría parcial conservada. Ambas actas históricas CA-MC12 y CA-MCC10 fueron aportadas y contrastadas.
- Adenda A: preedición reproducida (30 entradas históricas y 28 residuales); CA-AD01 aprobado con tres salvedades de instrumentación/documentación, sin atribuir certificación retrospectiva al sello de EXP-02. Adenda B: PASS experimental reportado, auditoría PARTIAL preservada; 172 PC, 40 regresiones, 12 mutaciones y dos procesos reproducidos, integración efectiva de CM-04.
- RF: 3/3 áreas, 5/5 contrastes principales, 42/42 casos/controles, 61/61 regresiones focalizadas, 11/11 detectores y 2/2 procesos reproducidos exactamente. Auditoría adicional: 172/172 PC de MET-01.6 y reproducción de los contraejemplos exactos anteriores. Huella consolidada RF: 1e7c54b97217d4fc51d96d30753083e88494db7a97044bfbfb0da25af83887b4. Dos mensajes de error de fechas imposibles en baseline difirieron por versión de Python, sin cambio de tipo, estado ni resultado corregido.
- Se contrastaron ZIP, CRC, manifiesto (40/40), acta RF, dos módulos modificados y referencias históricas. Los 9.022 archivos protegidos tienen inventarios concordantes documentalmente, sin acceso físico independiente a todo el árbol Windows; 702 rutas sensibles/de transporte y cuatro privadas/restringidas/caché no se acreditan por contenido. Persiste la excepción histórica de MET-01.2.

### Hallazgos cerrados sintéticamente
HA-32 identidad/temporalidad, HA-33 dependencias/estados, HA-34 dominios/acreditación de salidas, HA-35 integración CM-04 a CM-06 y transferencias, HA-36 agregación y contexto. Cierre acotado a contratos, rutas y evidencia contrastados, no garantía de ausencia universal de defectos.

### Referencias de integridad
| Artefacto | SHA-256 |
|---|---|
| EXP-01 ZIP | 78dd65450571ec8f9710536fd79721c5da57f7aaebdd98235b1938cb9c61e099 |
| EXP-02 ZIP | aafca45487ab29c08ecbec9c1ece4704c68668d7ea6ebb1e450766a8c6c65023 |
| Adenda A ZIP | 9927629a6ba2a7778b22213777b7175595255e6a4a58f01a6687236719de1edb |
| Preacta CA-AD01 | d8bf3481bdced40525a10b52676d608b04d39fcd387ce521d2798451311bb10a |
| Adenda B ZIP | baf80da78753c3611b6cfc2d04559bbcdb569753842e1620c94e22c23bd80407 |
| Acta CA-AD08 | 21a83e94d76166c5e98ab2a68362e09c79b71ed301d4a666f40590b31f9371cd |
| RF ZIP | 885f6c75ff5869b75807fea0fc6cdf5769d11cfaecf167624e706f5e0e259bac |
| Acta RF | b40420e91c88c951d43023fc227babc0f0d2d7038c6f0d04061c26b752b03c43 |

Referencia local: methodology/MET-01.6-EXP-02-ADENDA/revision_RF/copia/ (motor final, módulos no modificados de fase B y dependencias acreditadas). Usar los hashes del paquete y sus referencias para reconstruir, no confundir con el motor anterior de fase B.

### Continuidad
Se autoriza iniciar MET-01.7 bajo desarrollo incremental basado en riesgo: especificación y experimentación unificadas; autonomía correctiva dentro del alcance; pruebas de impacto automatizadas; auditoría consolidada y entrega de capacidad integrable. No generar documentos redundantes ni cambiar oráculos para alcanzar PASS. N3 no acredita N4 empírico, N5 operativo, N6 producción, rentabilidad ni límite de 60 minutos. Mantener HA-18 diferido a MET-01.12, SGC suspendida y knowledge/ 0.3.0 sin cambios. Esta conclusión es el registro esencial, no una nueva investigación.
