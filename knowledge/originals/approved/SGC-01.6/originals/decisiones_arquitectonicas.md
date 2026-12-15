# Registro de decisiones propuestas · INV-05

Cada estado identifica la condición principal para avanzar. Las propuestas comparten las restricciones de uso, presupuesto y consentimiento del piloto. Una decisión aprobable no concede permiso de ejecución.

## ADR-01 · Núcleo operativo

**Aprobable con evidencia existente**

| Aspecto | Registro |
|---|---|
| Problema | Dependencia de plataforma |
| Alternativas | ChatGPT, CLI Python o GUI |
| Decisión propuesta | Elegir CLI modular local |
| Justificación | Los bancos corren desde PowerShell |
| Evidencia y límite | 04.2 PT-11 y 04.4 PT-48 |
| Consecuencias | Un único núcleo para automatización |
| Riesgo | Mayor responsabilidad local |
| Revisar | Si se demuestra necesidad de GUI |

## ADR-02 · Integración

**Pendiente de validación real**

| Aspecto | Registro |
|---|---|
| Problema | El diagnóstico no ejecuta herramientas |
| Alternativas | Extender main o extraer adaptador |
| Decisión propuesta | Adaptador inyectado por proveedor |
| Justificación | Preserva referencia y controla efectos |
| Evidencia y límite | INV-03 declarada y 04.1 |
| Consecuencias | Nueva fábrica con OAuth y catálogo |
| Riesgo | Esquema y SDK incompatibles |
| Revisar | Tras catálogo real autorizado |

## ADR-03 · Sesiones

**Pendiente de validación real**

| Aspecto | Registro |
|---|---|
| Problema | Equilibrar latencia y tráfico |
| Alternativas | Por intento o reutilizable |
| Decisión propuesta | Reutilizable configurable con alternativa por intento |
| Justificación | Menos tráfico en banco |
| Evidencia y límite | 04.4 PT-29 a PT-31 y PT-43 |
| Consecuencias | Medir apertura, catálogo y cierre |
| Riesgo | Sesión vencida o presión de cuota |
| Revisar | Tras ensayos reales de tolerancia |

## ADR-04 · Control

**Provisional**

| Aspecto | Registro |
|---|---|
| Problema | El saldo se reinicia por base |
| Alternativas | Por ejecución, coordinador local o solo saldo remoto |
| Decisión propuesta | Libro SQLite global con conciliación |
| Justificación | Comparte reservas entre procesos del mismo equipo |
| Evidencia y límite | 04.4 ledger y carry |
| Consecuencias | Serializar decisiones de admisión |
| Riesgo | Gasto externo no observado |
| Revisar | Antes de dos procesos o cuentas compartidas |

## ADR-05 · Unidades y derechos

**Pendiente de confirmación del proveedor**

| Aspecto | Registro |
|---|---|
| Problema | Faltan reglas aplicables |
| Alternativas | Suponer equivalencias o bloquear |
| Decisión propuesta | Bloquear consumo y retención desconocidos |
| Justificación | Evita estimaciones comerciales ficticias |
| Evidencia y límite | Solo métricas HTTP y MCP locales |
| Consecuencias | El piloto puede quedar bloqueado |
| Riesgo | Cambios de condiciones |
| Revisar | Al recibir evidencia aplicable o cambiar plan |

## ADR-06 · Almacenamiento

**Provisional**

| Aspecto | Registro |
|---|---|
| Problema | Separar cuota y ciclo de vida del dato |
| Alternativas | SQLite única, por ejecución, dos bases o archivos |
| Decisión propuesta | Dos bases con acuses idempotentes |
| Justificación | Permite políticas distintas |
| Evidencia y límite | 04.3 PT-24 y 04.4 PT-46 en bases aisladas |
| Consecuencias | Diseñar reconciliación explícita |
| Riesgo | Datos sin acuse |
| Revisar | Si falla recuperación cruzada o resulta excesiva |

## ADR-07 · Originales

**Pendiente de confirmación del proveedor**

| Aspecto | Registro |
|---|---|
| Problema | Reproducibilidad condicionada |
| Alternativas | Efímero, BLOB o JSON |
| Decisión propuesta | Preferir BLOB autorizado y preparación temporal permitida |
| Justificación | Evitar duplicación y preservar evidencia |
| Evidencia y límite | 04.2 PT-11 y 04.4 PT-45 |
| Consecuencias | Purga coordinada de derivados |
| Riesgo | Prohibición de conservar cuerpos |
| Revisar | Ante cambio de permisos |

## ADR-08 · Identidad temporal

**Provisional**

| Aspecto | Registro |
|---|---|
| Problema | Correcciones alteran muestras históricas |
| Alternativas | Solo vigente o revisiones con doble corte |
| Decisión propuesta | Instantáneas por tiempo efectivo y conocimiento |
| Justificación | Evita usar información futura |
| Evidencia y límite | 04.3 PT-26 valida historial, corte sin probar |
| Consecuencias | Guardar contexto de revisión autorizado |
| Riesgo | Tiempos de disponibilidad desconocidos |
| Revisar | Tras observar semántica real de corrección |

## ADR-09 · Presencia

**Aprobable con evidencia existente**

| Aspecto | Registro |
|---|---|
| Problema | Nulo y ausente producen estadísticas diferentes |
| Alternativas | Rellenar o representar presencia |
| Decisión propuesta | Distinguir cero, ausente y nulo |
| Justificación | Permite explicar denominadores |
| Evidencia y límite | 04.3 PT-27 |
| Consecuencias | Control explícito por medida |
| Riesgo | Interpretación de parche errónea |
| Revisar | Si la fuente define otras convenciones |

## ADR-10 · Cálculo

**Provisional**

| Aspecto | Registro |
|---|---|
| Problema | Coste analítico desconocido |
| Alternativas | Posterior o incremental |
| Decisión propuesta | Posterior como referencia y comparar incremental |
| Justificación | Facilita repetición y auditoría |
| Evidencia y límite | 04.4 no midió análisis |
| Consecuencias | Congelar muestra antes de calcular |
| Riesgo | Tiempo insuficiente al final |
| Revisar | Tras perfiles de coste y equivalencia |

## ADR-11 · Plazo

**Aprobable con evidencia existente**

| Aspecto | Registro |
|---|---|
| Problema | Un reinicio podría ampliar la ventana |
| Alternativas | Relativo por proceso o absoluto |
| Decisión propuesta | Persistir un solo vencimiento desde preparación |
| Justificación | Evita reinicio del presupuesto temporal |
| Evidencia y límite | 04.4 PT-33 a PT-36 y PT-47 |
| Consecuencias | Reservas dinámicas y cierre anticipado |
| Riesgo | Bloqueos de E/S |
| Revisar | Cuando existan medidas integrales |

## ADR-12 · Incertidumbre

**Aprobable con evidencia existente**

| Aspecto | Registro |
|---|---|
| Problema | Un corte deja efectos remotos ambiguos |
| Alternativas | Reenvío o conciliación |
| Decisión propuesta | Retener cargo y no repetir automáticamente |
| Justificación | No depende de ejecución remota exactamente una vez |
| Evidencia y límite | 04.3 EX-01 y EX-02, 04.4 caso 50 |
| Consecuencias | Puede requerir resolución humana |
| Riesgo | Reserva retenida |
| Revisar | Con mecanismo acreditado de conciliación |

## ADR-13 · Credenciales

**Pendiente de autorización del usuario**

| Aspecto | Registro |
|---|---|
| Problema | Continuidad tras reinicio |
| Alternativas | Memoria o custodia persistente local |
| Decisión propuesta | Mantener memoria y diferir persistencia |
| Justificación | Reduce exposición innecesaria |
| Evidencia y límite | 04.1 MemoryTokenStorage |
| Consecuencias | Puede requerir nueva interacción |
| Riesgo | Rotación no probada |
| Revisar | Si el usuario necesita continuidad y autoriza custodia |

## ADR-14 · Piloto

**Pendiente de autorización del usuario**

| Aspecto | Registro |
|---|---|
| Problema | Falta evidencia deportiva real |
| Alternativas | Extracción amplia o lectura mínima escalonada |
| Decisión propuesta | Ficha de autorización y una lectura candidata |
| Justificación | Limita exposición y mide fronteras reales |
| Evidencia y límite | INV-03 solo control y 04 sintética |
| Consecuencias | No valida producción |
| Riesgo | Exceso por tráfico auxiliar |
| Revisar | Tras permiso y presupuesto verificables |
