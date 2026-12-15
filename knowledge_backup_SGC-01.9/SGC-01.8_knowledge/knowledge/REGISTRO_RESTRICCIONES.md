# REGISTRO RESTRICCIONES

Versión: 0.1.0 | SGC-01.2 | 2026-12-15

Estado: consolidación candidata para revisión; no sustituye especificaciones originales.

| ID propuesto | Restricción recuperada | Estado / fuente |
|---|---|---|
| R-01 | Objetivo cero costes adicionales obligatorios | Aprobación histórica resumida |
| R-02 | Python local, sin nube de ejecución, sin API OpenAI ni dependencia de ChatGPT/Codex en producción | Contexto histórico; INV-05 arquitectura candidata |
| R-03 | StatsHub única fuente estadística contemplada; no recolección manual | Contexto histórico |
| R-04 | No consultas estadísticas reales ni almacenamiento/reutilización de datos reales hasta confirmar permisos del proveedor | Contexto histórico; plan_INV-06.md |
| R-05 | Límites del proveedor no acreditados operativamente: 300/día, 30/min, 4 concurrentes, 200 entidades/día son referencias pendientes de confirmación; no asumir saldo | Contexto histórico; politica_consumo_global.md |
| R-06 | 60 minutos integrales desde aceptación hasta cierre, incluye preparación, OAuth, extracción, normalización, análisis, informe y cierre; reinicio no amplía plazo | politica_operativa_60min.md |
| R-07 | Control global de consumo, reservar cierre, bloquear saldo desconocido, preservar cargos inciertos | politica_consumo_global.md; plan_INV-06.md |
| R-08 | PoC real mínima: permiso previo, una lectura, sin reintentos ni paginación estadística adicional, parar ante incertidumbre | plan_INV-06.md; autorización pendiente |
| R-09 | Experimentos sintéticos según protocolo: stdlib local, sin red, instalaciones, OAuth, commits o cambios globales; proteger originales | protocolos MET y SGC-01.1 |
| R-10 | No fuga temporal: corte prepartido y disponibilidad conocida, versiones separadas | politica_temporal.md; MET-01.4-A |
| R-11 | No imputar desconocidos como cero; unidades, periodos, exposición y modalidad explícitos | MET-01.2 y MET-01.3 |
| R-12 | No forzar picks; EV positivo documentado, calidad y robustez; sin garantías ni persecución de pérdidas | REQ resumido |
| R-13 | Sin umbrales universales de muestra ni cambios de modelo por resultados aislados | REQ/MET resumidos |
| R-14 | Separar observación real y ajuste comercial; no asumir equivalencia de sustitutos | REQ resumido |
| R-15 | No exportar secretos o datos no autorizados; Drive solo documental, dentro de cuota disponible | SGC aprobado |
| R-16 | No modificar originales ni reconstruir norma ausente sin aprobación; persistencia previa a C | SGC aprobado |

Los identificadores R son nuevos índices documentales, no nuevas restricciones. Las reglas específicas de cada protocolo prevalecen dentro de su alcance autorizado; no extrapolar permisos de una prueba a otra. Fuentes INV-05 disponibles en paquete SGC-01.1_fuentes_documentales.zip; actas históricas REQ pendientes de recuperación. No se ha verificado respuesta del proveedor ni cuota actual.
