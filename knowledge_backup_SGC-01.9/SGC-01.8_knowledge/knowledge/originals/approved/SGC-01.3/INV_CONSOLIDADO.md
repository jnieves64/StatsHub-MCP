# SGC-01.3 — Consolidación técnica INV
Versión 0.1.0 candidata | 2026-12-15 | aprobación pendiente de esta consolidación.

## Alcance y precedencia
Los originales de research/ se preservan byte a byte. Los resúmenes siguientes son índices interpretativos, no sustituyen protocolos ni actas. Evidencia documental de una ejecución no equivale a repetirla. No se realizaron consultas StatsHub ni se ejecutó código histórico. Las referencias comerciales son históricas y no verificadas actualmente. SGC-01.2 fue aprobado expresamente en el turno anterior; su incorporación local sigue pendiente.

## Inventario y resultados
| ID | Estado técnico recuperado | Evidencia y límites |
|---|---|---|
| INV-01 | Investigación documental | Resumen histórico: endpoint https://www.statshub.com/mcp, documentación https://www.statshub.com/ai; original y vigencia pendientes. |
| INV-02 | Investigación de permisos y cuotas | Referencias 300/día, 30/min, 4 concurrentes, 200 entidades/día; no son saldo ni autorización. Consulta al proveedor pendiente de respuesta acreditada. |
| INV-03 | Cliente 0.1.1, autenticación y catálogo reales declarados | INV-04.1/informe_tecnico.md documenta antecedente: registro dinámico, tokens, 3600 s, servidor 1.0.0, protocolo 2025-11-25, 30 herramientas, cero consultas estadísticas. Renovación no probada. Informe original pendiente. |
| INV-04.1 | Auditoría local sintética | 38 dependencias contrastadas, siete archivos protegidos; CallToolResult a JSON y SQLite en memoria; sin tráfico StatsHub. |
| INV-04.2 | Transferencia sintética | 12 pruebas, 41 invocaciones, 58 apariciones, 43 únicas, 15 repeticiones; lectura independiente. No demuestra transporte real ni SSE. |
| INV-04.3 | Persistencia y recuperación sintéticas | 16 pruebas, dos cortes, 12 regresiones; 70 envíos, 68 cuerpos recibidos y persistidos; no garantiza exactamente una ejecución remota. |
| INV-04.4 | Capacidad sintética | 20 pruebas, 29 escenarios físicos, 20 ventanas virtuales; 978 trabajos planificados, 960 exitosos, 13 pendientes, 5 inciertos. No acredita cuota real ni análisis integral en 60 minutos. |
| INV-04.5 | Sugerida, no ejecutada | Antecedente resumido; no elevar estado. |
| INV-05 | Arquitectura candidata | 34 componentes, nueve capas, tres alternativas, 14 ADR, 17 riesgos; entrega documental, no implementación. |
| INV-06 | Plan de PoC real mínima | Plan original preservado en INV-05; presupuesto autorizado cero; bloqueada hasta permisos y ficha explícita. |
| INV-07 | Pendiente | Repetición integral de extracción; protocolo original no localizado. |
| INV-08 | Pendiente | Capacidades comerciales; protocolo original no localizado. |

## Decisiones y límites transversales
Python independiente mediante SDK MCP, CLI local, sin dependencia de IA en ejecución; arquitectura B candidata frente a A (plataforma IA) y C (GUI). Separar control y datos, libro global, identidad y revisión temporal, estados de presencia, credenciales y cierre. No convertir las 14 ADR propuestas en actas aprobadas: conservar su estado documental y recuperar aprobación original. Las restricciones R-01–R-16 de SGC-01.2 permanecen vigentes. El plan INV-06 exige permiso verificable, límites por dimensión, una lectura sin reintento ni página adicional, custodia autorizada, conciliación y parada ante incertidumbre. La autorización de diseño no autoriza tráfico.

## Referencias
Para INV-04.1–04.4 e INV-05 consultar originals/research/<ID>/informe_tecnico.md o informe_arquitectonico.md y resultados.json. Para políticas, decisiones y plan INV-06 consultar originals/research/INV-05/. Los archivos fuentes.md preservan referencias bibliográficas históricas; no se revalidaron en línea. INV-01/02/03/04.5/07/08 incluyen antecedentes resumidos, no originales completos.
