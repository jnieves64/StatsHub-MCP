# INV-06 · Propuesta de prueba real mínima

**Sin ejecutar.** El presupuesto autorizado en INV-05 es cero. Esta propuesta no concede permisos. La meta mínima de INV-06 es verificar una sola lectura útil, capturada programáticamente, persistida y analizada localmente en el alcance que se autorice. No demostrar rendimiento a escala.

## Puerta previa obligatoria

Obtener documentación aplicable del proveedor por canal autorizado. Identificar fecha, plan, ámbito de cuenta, método de contabilización, límites, coste, autorización para cliente independiente y automatización, registro, renovación, concurrencia, almacenamiento de cuerpos y metadatos, retención, reutilización, derivados, respaldos y eliminación. Confirmar reversibilidad y ausencia de coste adicional. Si la confirmación no cubre un uso, excluirlo. Si afecta al objetivo mínimo, no iniciar la prueba.

Preparar una ficha cerrada por el usuario **antes de toda conexión**. Especificar fecha, hora de expiración, equipo, perfil de cuenta sin secretos, responsable, evidencia de permisos, saldo verificable, alcance de lectura, datos permitidos y procedimiento de limpieza. El permiso de preparar una propuesta no autoriza a ejecutarla.

| Límite de ficha | Condición para habilitar |
|---|---|
| HTTP total y por ventana | Máximo entero aprobado incluyendo descubrimiento, callback pertinente, catálogo y cierre. Identificar qué eventos son locales. |
| OAuth | Máximos separados para registros, autorizaciones, canjes y renovaciones. Desactivar cualquier ruta no autorizada. |
| MCP de control | Tope de inicializaciones, páginas de catálogo y reconexiones, con margen de cierre. |
| Herramientas | Candidata de una llamada de lectura sin reintentos, sujeta a aprobación y saldo. Ninguna segunda página automática de datos. |
| Entidades y unidades comerciales | Límite explícito en cada dimensión aplicable y máximo total verificable. No inferir equivalencia por llamada. |
| Coste y tiempo | Cero coste adicional. Duración aprobada con tope integral de 60 minutos y reserva de salida. |
| Datos | Ruta autorizada, tamaño máximo, permisos de almacenamiento y fecha o condición de eliminación. |

No aceptar blancos, infinitos ni valores asumidos como permiso. Usar el menor tope compatible por dimensión entre autorización, contrato y saldo conservador. Dimensiones no aplicables requieren justificación documentada. Verificar que el SDK permite observar y detener los flujos automáticos antes de enviar. Si no es posible limitar el tráfico comprometido, suspender. Concurrencia candidata inicial de una operación de herramienta en vuelo, sin convertirla en configuración definitiva.

## Progresión y criterios de salida

1. **Sin red.** Revisar integridad, plan, espacio de disco, política, reloj, custodia y registros saneados. Comprobar que la fase no necesita instalar componentes. Verificar posibilidad de rollback local y de cerrar sin consumir la reserva de otra fase.
2. **Solo control autorizado.** Iniciar OAuth y sesión únicamente dentro de la ficha. Cronometrar preparación, autorización, inicialización y páginas. Enumerar lo mínimo necesario con control de cursores. Presentar nombre y esquema de una herramienta, indicación de lectura confirmada, argumento mínimo, alcance y peor coste. Si la herramienta o los argumentos exactos no estaban aprobados, detenerse y obtener autorización específica antes de tools/call. No inventar identificadores.
3. **Lectura mínima.** Reservar globalmente y revalidar reloj. Emitir una invocación con correlación local. Medir comienzo, llegada, tamaño, coste observado si es acreditable, errores y latencia. Conservar solo el material autorizado. Diferenciar bytes observados, resultado SDK y JSON canónico. No generar valores faltantes, seguir enlaces ni pedir páginas adicionales.
4. **Verificación local.** Cerrar transporte y verificar cuerpo, modelo, huella y lectura de SQLite desde otro proceso. Comparar rutas, claves, tipos, nulos, unidades, metadatos, paginación y errores. Recalcular huellas sobre el mismo nivel de representación. Sin acceso a bytes del servidor no afirmar identidad extremo a extremo.
5. **Procesamiento mínimo.** Elegir un único grano y una magnitud realmente disponible cuya definición se haya confirmado. Registrar muestra, número de observaciones conocidas, ausentes y válidas. Calcular una medida descriptiva solo con definición aprobada y datos suficientes. Repetir localmente sobre la misma instantánea si está permitido y comparar. Si no hay medida interpretable, declarar parcial sin ampliar la extracción.
6. **Cierre y evaluación.** Registrar tiempos de pared, CPU, bytes, escritura, reapertura, normalización, cálculo, informe y cierre. Conciliar el libro y el saldo. Verificar fecha de baja o eliminación inmediata si corresponde. Entregar informe local sin secretos ni contenido fuera de permiso.

## Parada y evaluación

Parar al primer indicio de coste nuevo, saldo opaco, cambio de permiso, error de autorización, registro no permitido, catálogo incompatible, efecto externo, límite insuficiente, 429, 5xx, timeout, fallo de disco, inconsistencia de huella o pérdida de margen. No reintentar automáticamente. Conservar el cargo incierto, cerrar y describir la incidencia. Ningún fallo habilita presupuesto nuevo.

**Aprobación limitada** exige autorización verificable, cero excesos, lectura inequívoca, persistencia autorizada íntegra comprobada en otro proceso, trazabilidad hasta una medida reproducible y cierre dentro del plazo. **Parcial** si una parte autorizada fue demostrada pero otra carece de datos interpretables. **Bloqueada** si faltan condiciones o permisos antes del envío. **Fallida** si hay pérdida, exceso, violación de permisos o divergencia sin explicación. Una sola muestra no valida cuotas, renovación, concurrencia, completitud histórica ni producción.
