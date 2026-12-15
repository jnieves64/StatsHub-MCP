# Consumo compartido entre ejecuciones

## Autoridad y alcance

Proponer una base local de control común. El ámbito deriva del proveedor, contrato, cuenta pseudonimizada, recurso, entorno y periodo según reglas confirmadas. No usar ruta de ejecución, sesión, credencial rotada o PID como frontera de cuota. Configurar una ruta canónica y una identidad de almacén. Ante ausencia inesperada, restauración antigua o ruta divergente, congelar envíos. Crear una base nueva no concede saldo.

| Observación | Unidad técnica y correlación |
|---|---|
| HTTP | Un intercambio por método, categoría y estado. Incluir descubrimiento, notificaciones, redirecciones permitidas y cierre. |
| OAuth | Eventos de autorización, registro, canje y renovación, sin contenido sensible. Pueden tener transporte HTTP asociado. |
| MCP | Contar initialize, cada página de tools/list, cada tools/call y reapertura por separado. |
| Trabajos | Contar intentos, reintentos, aciertos locales y trabajos resueltos. Un acierto no implica envío. |
| Entidad | Clave de fuente, clase, identidad y periodo solo si se autoriza y se confirma esa dimensión. |
| Comercial | Regla versionada y acreditada que transforma eventos en cargos o máximos reservables. Desconocido nunca equivale a cero. |

Un mismo evento puede alimentar varias métricas. No sumarlas como si fueran cargos independientes. Un intento de herramienta consume un permiso de intento y referencia sus intercambios HTTP. Cada dimensión aplicable tiene un saldo propio.

## Protocolo de admisión propuesto

1. Planificar coste superior por dimensión, permisos, plazo y capacidad de cierre. Si se desconoce el máximo o el saldo, denegar la llamada correspondiente. Clasificar de antemano también el tráfico automático del SDK. Si no puede limitarse, no iniciar la sesión.
2. En una transacción corta BEGIN IMMEDIATE, verificar versión de política, reloj, pausa global, topes por periodo, ventanas móviles, concurrencia y reservas obligatorias. Calcular para cada dimensión **disponible = techo confirmado − cargos locales conciliados − reservas activas − inciertos − consumo externo acotado − margen protegido**. Cada importe pertenece a un solo conjunto. Si el proveedor da saldo neto usarlo como ancla y descontar solo incrementos posteriores no incluidos. Aplicar el mínimo de límites locales y contractuales compatibles.
3. Aceptar solo si el nuevo vector cabe íntegro. Preservar reservas de cierre y de trabajos obligatorios. Insertar permiso único con idempotencia por ámbito, ejecución, trabajo y número de intento. Las entidades únicas requieren restricción de unicidad por ámbito, periodo y entidad. Serializar dos primeros accesos a la misma entidad hasta conocer su tratamiento. Confirmar antes de la red. Un bloqueo SQLite implica espera acotada o denegación, nunca acceso alterno.
4. Consumir el permiso una sola vez mediante transición condicional de reservado a despachando con versión de propiedad. Revalidar cuota, frecuencia y tiempo justo antes del envío. No mantener una transacción abierta sobre red. Un permiso expirado no habilita otro envío automático. Registrar por separado hora de cargo y evidencia de envío.
5. Cerrar el intento por identificador mediante evento idempotente. Al recibir, imputar según reglas confirmadas aun si falla la herramienta. Con prueba de no envío revocar la reserva. Tras envío posible y sin resultado mantener el máximo como incierto. Al reiniciar, liberar solo reservas con prueba de que nunca alcanzaron despacho. No reasignar automáticamente trabajos en vuelo al caducar un bloqueo de proceso.
6. Cada reintento crea otro intento y reserva. Una reducción de cuota o 429 bloquea nuevas admisiones en el ámbito, comparte la fecha de reanudación y reevalúa reservas. No descontar de nuevo lo que ya contabilizó el proveedor. El reinicio de una ventana comercial exige regla de calendario y zona horaria confirmadas. Un plazo de trabajo nuevo no reinicia el acumulado.

```mermaid
stateDiagram-v2
  [*] --> Reservado
  Reservado --> Revocado: no envío probado
  Reservado --> Despachando: permiso consumido
  Despachando --> Observado: respuesta identificada
  Despachando --> Incierto: pérdida de confirmación
  Observado --> Conciliado: coste acreditado
  Incierto --> Conciliado: evidencia externa suficiente
```

## Consumo fuera del motor

Otras aplicaciones o equipos no comparten este libro. Solicitar un saldo oficial con marca temporal y alcance, o un presupuesto segregado verificable y exclusividad operativa. Anotar fuente, desfase y ajustes con autor y motivo, sin sobrescribir el histórico. Si existe una cota superior demostrable para el gasto ajeno reservarla. Si no se puede acotar ni aislar, suspender operaciones sujetas a cuota y permitir solo tareas locales autorizadas. Un porcentaje arbitrario no resuelve la falta de saldo.

## Validación pendiente antes del uso concurrente

Exigir dos procesos compitiendo por el último permiso con un solo ganador, doble confirmación sin doble cargo, misma entidad simultánea, caída entre reserva y red, caída tras envío, reloj atrasado, cambio de cuota, recuperación de copia antigua y conciliación externa. Comparar eventos de aplicación con registro independiente. INV-04.4 demostró reserva en una base experimental por ejecución, sin probar esta coordinación global.
