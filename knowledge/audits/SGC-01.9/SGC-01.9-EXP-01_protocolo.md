# SGC-01.9-EXP-01 — Protocolo de auditoría e instalación
Versión 1.0.0 candidata; autorización de ejecución mediante entrega de este protocolo a Codex. Base congelada 0.2.0. El usuario aprobó SGC-01.8 en el mensaje inmediatamente anterior a esta actividad; preservar el ZIP sin editar sus cabeceras históricas.

## Entradas y límites
ZIP SGC-01.8_knowledge.zip, SHA-256 656dfed38540b4b89f68ba873d1c4274361c1f3b9b1c9458e0d0d0c014a1ae52. Raíz esperada C:\Users\jnieves4\StatsHub-MCP; confirmar, no adivinar otra. Python local existente, biblioteca estándar. Sin red, OAuth, StatsHub, pip, Git, cambios globales, ejecución de código histórico ni Drive. No leer credenciales del proyecto ni directorios restringidos. No ejecutar MET-01.4-C. Trabajar en directorio temporal externo al proyecto; conservar evidencias fuera de knowledge y del proyecto. Si falta entrada, informar BLOCKED. No buscar archivos privados fuera del alcance autorizado.

## Procedimiento
1. Registrar ruta real, versión Python, ruta ZIP, tamaño, hash. Inventariar antes de cualquier escritura todos los archivos regulares del proyecto accesibles, con ruta relativa, tamaño y SHA-256; excluir contenido de credenciales, cachés de autenticación y áreas restringidas, registrar solo metadatos permitidos y motivo; no seguir enlaces, junctions ni reparse points. Registrar directorios inaccesibles y alcance exacto. Reutilizar política de exclusiones de SGC-01.1 si disponible y compatible; no afirmar protección de contenido excluido. Si knowledge existe, no tocarlo: instalación BLOCKED; auditoría externa puede continuar.
2. Validar hash antes de abrir ZIP. Inspeccionar directorio central: rutas relativas bajo knowledge/, sin .., absolutas, unidades, ADS, nombres reservados Windows, puntos/espacios finales, colisiones casefold o Unicode normalizado, enlaces o tipos especiales, duplicados, cifrado; limitar 10000 entradas, 256 MiB descomprimidos por archivo y 1 GiB acumulado (también para inspección anidada). Verificar CRC. Extraer solo a directorio nuevo externo, sin seguir enlaces. Ante anomalía, detener extracción.
3. Independientemente del verificador incluido, validar manifest.json: 240 entradas únicas, 241 archivos incluyendo manifiesto, rutas seguras, tamaños y SHA-256 exactos, sin extras. Revisar estáticamente tools/verificar.py antes de ejecutarlo con Python local (-B), registrar stdout, stderr saneado y exit code. No ejecutar otros scripts. Comparar ambos resultados.
4. Validar references/indice_procedencia.json: 236 pares únicos package/member, 215 hashes únicos, 21 repeticiones; cada destino seguro y existente, tamaño y hash exactos. Contrastar los seis manifiestos preservados y audits/integracion.json; si ZIP originales disponibles en ubicación autorizada, comparar miembros byte a byte y hash externo; si no, declarar verificación interna, no independiente de los originales. Preservar discrepancias sin corregirlas. Validar también ZIP históricos mediante lectura segura sin ejecutar contenido.
5. Comprobar los 13 maestros/entradas de raíz (00–09, REGISTRO_RESTRICCIONES, AGENTS, INSTALACION), carpetas requirements, architecture, methodology, experiments, audits, references, originals, schemas, tools. Contrastar registros CSV de decisiones (53 IDs), hallazgos (37 IDs), pendientes (61 IDs del inventario histórico dentro de ZIP SGC-01.1 y registro maestro). Comparar identificadores, estados y asignaciones, no solo recuentos. Revisar INV-01–08 y subetapas, REQ-01.1–8, MET-01.1–16; distinguir original, parcial, resumen, propuesta y pendiente. Confirmar HA-10/18/19–21, HA-11–17 y MET-01.4-C bloqueada. Registrar aprobación reciente de SGC-01.8 como posterior a la instantánea, sin editarla.
6. Resolver enlaces Markdown relativos e índices JSON/CSV con contexto de archivo, anclas cuando sea viable; distinguir enlaces externos (no acceder), referencias históricas, ambiguas y rotas. Agrupar nombres iguales con hashes distintos y duplicados exactos; comparar 49 homónimos y 159 grupos históricos sin exigir que coincidan con el subconjunto integrado. Revisar precedencia de AP/ID/madurez; no resolver conflictos por fecha. Registrar cobertura por fuente y limitaciones.
7. Inspeccionar únicamente el paquete documental, incluidos ZIP anidados (profundidad máxima 5), texto UTF-8/UTF-16 y formatos estructurados legibles, sin ejecutar código. Buscar claves privadas, tokens, contraseñas, cookies, credenciales OAuth, .env, datos personales y datos deportivos reales cuya retención no esté autorizada. Distinguir nombres de campos, ejemplos sintéticos y valores reales; no copiar valores sensibles a logs, informes ni ZIP. Registrar ruta, categoría, ubicación y estado redactados; formatos opacos o límites excedidos quedan NO_INSPECCIONADO. Ante secreto confirmado, sospecha material no resuelta o retención dudosa, bloquear instalación y sincronización; solicitar revisión, no borrar ni editar originales. Escaneo heurístico no certifica ausencia absoluta. Drive requiere revisión específica y autorización posterior incluso si el escaneo pasa.
8. Evaluar criterios CA-A01–16 y restricciones antes de instalar. Diagnósticos con pendientes históricos pueden ser PASS con limitaciones si se preservan y describen; pérdidas, corrupción o contradicciones críticas bloquean. Si un control bloqueante falla o no puede verificarse, no instalar. Registrar NOT_RUN en fases dependientes.
9. Si apto, confirmar destino ausente; crear copia provisional hermana de knowledge dentro de raíz, nombre exclusivo, sin sobrescribir. Verificar independientemente y con verificador incluido. Renombrar a knowledge mediante operación Windows que falle si destino existe; no usar replace ni merge. Si falla, conservar provisional identificada y reportar; no eliminar contenido preexistente. Verificar instalación final contra manifiesto y ZIP. Si falla después del renombrado, marcar instalación no apta y detener, sin reparación automática.
10. Repetir inventario protegido con idéntico alcance, excluir exclusivamente nueva knowledge y provisional propia si permanece; comparar rutas, tamaños, hashes y metadatos permitidos. Reportar altas, bajas, cambios y exclusiones. No atribuir igualdad a archivos no leídos. Registrar comandos y restricciones observables; no afirmar telemetría OS inexistente.
11. Emitir resultados por criterio PASS/FAIL/BLOCKED/NOT_RUN con evidencia y limitaciones; separar dictamen de instalación, cobertura normativa y aptitud futura Drive. No cerrar hallazgos ni elevar madurez. No modificar base 0.2.0 ni maestros. Preparar evidencias fuera del proyecto, sin secretos, sin copiar datos restringidos.

## Criterios congelados
- CA-A01: Raíz y Python. Bloqueante
- CA-A02: Hash externo. Bloqueante
- CA-A03: Extracción segura y CRC. Bloqueante
- CA-A04: 240 archivos y manifiesto. Bloqueante
- CA-A05: 236 correspondencias. Bloqueante
- CA-A06: 215 contenidos únicos. Bloqueante
- CA-A07: Maestros y entradas. Bloqueante
- CA-A08: Cobertura INV REQ MET. Diagnóstico
- CA-A09: 53 decisiones. Bloqueante
- CA-A10: 37 hallazgos. Bloqueante
- CA-A11: 61 pendientes. Bloqueante
- CA-A12: Referencias internas. Diagnóstico
- CA-A13: Duplicados y conflictos. Diagnóstico
- CA-A14: Precedencia y aprobación. Diagnóstico
- CA-A15: Seguridad y retención. Bloqueante
- CA-A16: Destino ausente. Bloqueante
- CA-A17: Copia provisional. Bloqueante
- CA-A18: Instalación definitiva. Bloqueante
- CA-A19: Preservación preexistente. Bloqueante
- CA-A20: Restricciones. Bloqueante
- CA-A21: Evidencias reproducibles. Bloqueante
- CA-A22: Aptitud futura Drive. Diagnóstico

## Entregables mínimos
protocolo.md (copia exacta), resultados.json, matriz_criterios.csv, inventario_antes.csv, inventario_despues.csv, diferencias.csv, exclusiones.csv, integridad_paquete.json, procedencia.csv, cobertura.csv, referencias.csv, conflictos.csv, seguridad_redactada.csv, instalacion.json, comandos_saneados.log, informe_tecnico.md, scripts de auditoría propios, manifest.json (excluirse a sí mismo). Empaquetar SGC-01.9_evidencias_auditoria.zip, verificar CRC y hashes; informar SHA-256 externo, ruta de instalación si existe, conteos y bloqueos. No incluir tokens, datos reales restringidos, entorno virtual ni archivos originales innecesarios.

## Dictamen
PASS de instalación solo si todos los bloqueantes aplicables pasan y destino verificado; FAIL ante discrepancia comprobada; BLOCKED ante precondición no acreditada. Diagnósticos parciales no equivalen a cobertura normativa completa. SGC-01.10 y MET-01.4-C no autorizados. Entregar evidencias a ChatGPT para auditoría independiente antes de cerrar SGC-01.9.
