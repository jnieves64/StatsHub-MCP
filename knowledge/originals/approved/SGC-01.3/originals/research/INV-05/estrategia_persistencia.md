# Persistencia candidata y ciclo de vida

| Opción | Ventaja | Limitación y destino |
|---|---|---|
| SQLite por ejecución | Aislamiento sencillo y exportación reproducible | Fragmenta cuotas e histórico. Conservar para pruebas y expedientes autorizados. |
| Una SQLite compartida | Transacciones conjuntas y menos coordinación | Mezcla alta frecuencia de control con datos voluminosos y políticas de borrado. Alternativa para un piloto pequeño. |
| SQLite de control y SQLite de datos | Separa cuota y políticas de contenido, admite lectores locales y trazabilidad transversal | Exige conciliación entre confirmaciones. Preferencia provisional para la aplicación. |
| JSON vinculado por referencia | Facilita inspección y recuperación sin depender del modelo SDK | Referencias rotas, copias redundantes y purga más compleja. Solo como preparación o exportación autorizada. |

## Propiedad de la información

Control mantiene identificadores opacos, política, plan mínimo, reservas, intentos, estado, vencimiento UTC y referencias. Datos conserva exclusivamente lo autorizado por ámbito y finalidad. Preferir un cuerpo canónico de custodia en BLOB, sin duplicación permanente automática en JSON. Si el tamaño exige archivos, almacenar referencias relativas confinadas con longitud, hash y versión de formato. Los argumentos con contenido sujeto a restricciones se custodian en datos. No introducir tokens, cabeceras de autenticación ni retornos OAuth en ninguno.

El sobre conceptual relaciona origen y alcance, ejecución, trabajo, intento, sesión lógica e id RPC, herramienta y versión, argumentos originales permitidos e identidad normalizada, fechas UTC de envío y recepción, estado HTTP y clase MCP, tipo de contenido, cuerpo capturado y SHA-256 de sus bytes, representación SDK por alias, versión y huella de transformación. Distinguir evento o cuerpo de aplicación de flujo TCP. Conservar content, structuredContent, isError y _meta según permiso. Un resultado textual y su equivalente estructurado no se cuentan dos veces.

## Confirmación y recuperación

1. Confirmar reserva de control. Capturar el cuerpo permitido antes de proyectar y verificar longitud, correlación y huella. Si se habilita preparación local, usar archivo temporal restringido, sincronización, reemplazo y manifiesto independiente. Un hash comprueba integridad relativa, no autenticidad del emisor.
2. En el escritor de datos, insertar bajo clave única de intento cuerpo, modelo y evento pendiente de confirmación. Confirmar antes de marcar disponible en control. Evitar una segunda copia de contenido en la cola de eventos.
3. El coordinador aplica el evento una sola vez y enlaza control con los datos. Registrar el acuse en datos. No presuponer atomicidad entre dos bases. Si se corta entre pasos, verificar primero el contenido existente y repetir únicamente el acuse. Si falta confirmación del despacho, conservar incertidumbre presupuestaria de manera independiente del estado de normalización.
4. Normalizar en otra transacción. Mantener estados separados para captura, validación, normalización, cálculo y entrega. Un esquema nuevo o fallo de mapeo no requiere consultar de nuevo. Asociar cada revisión a fuentes, reglas y versión anterior. Igual contenido observado de nuevo añade procedencia sin duplicar versión. Conflictos se conservan para revisión, sin sustituir silenciosamente el vigente.
5. Comprobar integridad de SQLite, claves foráneas y huellas tras recuperación. Aislar preparados truncados o discordantes. Nunca reconstruir el original desde un modelo normalizado. Un fallo de disco bloquea nuevas capturas hasta recuperar capacidad y permisos.

## Restricciones desde el diseño

Política por clase de dato y finalidad con evidencia de autorización, vigencia, usos, derivados, respaldos, exportación y procedimiento de eliminación. Estado inicial sin almacenamiento de datos del proveedor, caché ni reutilización. Si solo se permite uso efímero, no prometer reproducibilidad histórica. Si el alcance exige conservar originales y está prohibido, detener la prueba y rediseñar con autorización expresa.

Al vencer permisos, impedir lecturas y reutilización, localizar originales, preparados, modelos, normalizados, índices, resultados, registros, copias y respaldos asociados. Eliminar o invalidar según instrucción aplicable, comprobar imposibilidad de reintroducirlos al restaurar y conservar solo evidencia mínima permitida. Incluir archivos auxiliares de SQLite. El borrado lógico de una fila no demuestra saneamiento físico. Si se exige una garantía no disponible, no almacenar. No se fija ningún TTL, plazo de retención ni derecho de uso.
