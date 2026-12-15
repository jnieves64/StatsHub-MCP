# 04 — Registro maestro de hallazgos

Versión candidata 0.1.0 | SGC-01.7 | ID-03 (parcial)

Aprobación SGC-01.6: explícita en el mensaje inmediatamente anterior a esta entrega.

Los estados históricos se preservan en originals/. Los estados consolidados no son nuevos dictámenes. CERRADO_REPORTADO conserva el cierre D2 sin certificar acta literal. Las asignaciones no históricas son propuestas organizativas. Severidad no recuperada no equivale a baja.

## Inventario

### HT-01 — Versión anunciada 0.1.1 frente a software_version 0.1.0

Estado: ABIERTO | Severidad: No recuperada | Integridad: ID-03

Tratamiento: Alinear metadatos en revisión autorizada

Responsable: INV / implementación futura

Evidencia: INV-04.1_informe.md; correspondencia ID según antecedentes

### HT-02 — requirements.txt UTF-16

Estado: ABIERTO | Severidad: No recuperada | Integridad: ID-03

Tratamiento: Acordar codificación y comprobar lectores

Responsable: INV / implementación futura

Evidencia: INV-04.1_informe.md; correspondencia ID según antecedentes

### HT-03 — Tokens y cliente solo en memoria

Estado: ABIERTO | Severidad: No recuperada | Integridad: ID-03

Tratamiento: Definir persistencia segura autorizada

Responsable: INV / implementación futura

Evidencia: INV-04.1_informe.md; correspondencia ID según antecedentes

### HT-04 — Cliente sin call_tool

Estado: ABIERTO | Severidad: No recuperada | Integridad: ID-03

Tratamiento: Integrar invocación y captura; pruebas sintéticas no acreditan cliente real

Responsable: INV / implementación futura

Evidencia: INV-04.1_informe.md; correspondencia ID según antecedentes

### HT-05 — Contador de consultas literal

Estado: ABIERTO | Severidad: No recuperada | Integridad: ID-03

Tratamiento: Instrumentar contador efectivo y conciliación

Responsable: INV / implementación futura

Evidencia: INV-04.1_informe.md; correspondencia ID según antecedentes

### HT-06 — Paginación sin máximo de cursores distintos

Estado: ABIERTO | Severidad: No recuperada | Integridad: ID-03

Tratamiento: Definir límites y salida controlada

Responsable: INV / implementación futura

Evidencia: INV-04.1_informe.md; correspondencia ID según antecedentes

### HT-07 — Renovación OAuth no probada

Estado: ABIERTO | Severidad: No recuperada | Integridad: ID-03

Tratamiento: Validar solo con autorización

Responsable: INV / implementación futura

Evidencia: INV-04.1_informe.md; correspondencia ID según antecedentes

### HT-08 — Ausencia de .git en raíz auditada

Estado: ABIERTO | Severidad: No recuperada | Integridad: ID-03

Tratamiento: Definir control de versiones; no inicializar sin autorización

Responsable: INV / implementación futura

Evidencia: INV-04.1_informe.md; correspondencia ID según antecedentes

### HA-01 — Denominador de posesión

Estado: ESTADO_NO_VERIFICADO | Severidad: No recuperada | Integridad: ID-04

Tratamiento: Cotejar definición y denominador

Responsable: MET-01.2 / recuperación documental

Evidencia: Antecedentes resumidos MET-01.2-D; acta original pendiente

### HA-02 — Denominador de paradas

Estado: ESTADO_NO_VERIFICADO | Severidad: No recuperada | Integridad: ID-04

Tratamiento: Cotejar definición y denominador

Responsable: MET-01.2 / recuperación documental

Evidencia: Antecedentes resumidos MET-01.2-D; acta original pendiente

### HA-03 — Cambio de ruta del entorno

Estado: ESTADO_NO_VERIFICADO | Severidad: No recuperada | Integridad: ID-04

Tratamiento: Preservar evidencia de entorno y autorización

Responsable: MET-01.2 / recuperación documental

Evidencia: Antecedentes resumidos MET-01.2-D; acta original pendiente

### HA-04 — Corrección de trazabilidad

Estado: ESTADO_NO_VERIFICADO | Severidad: No recuperada | Integridad: ID-04

Tratamiento: Recuperar corrección y evidencia

Responsable: MET-01.2 / recuperación documental

Evidencia: Antecedentes resumidos MET-01.2-D; acta original pendiente

### HA-05 — Ausencia de telemetría de SO

Estado: ESTADO_NO_VERIFICADO | Severidad: No recuperada | Integridad: ID-04

Tratamiento: Distinguir declaración de observación independiente

Responsable: MET-01.2 / recuperación documental

Evidencia: Antecedentes resumidos MET-01.2-D; acta original pendiente

### HA-06 — Disponibilidad de código para auditoría

Estado: ESTADO_NO_VERIFICADO | Severidad: No recuperada | Integridad: ID-04

Tratamiento: Recuperar evidencia de resolución

Responsable: MET-01.2 / recuperación documental

Evidencia: Antecedentes resumidos MET-01.2-D; acta original pendiente

### HA-07 — Identidad desconocida

Estado: MITIGADO_ABIERTO | Severidad: No recuperada | Integridad: ID-03

Tratamiento: Validación previa contra el registro; pruebas PT-D54; contraste local PASS

Responsable: MET-01.2 / revisión futura

Evidencia: EXP02_resolucion.csv; MET-01.4-A_original.txt para estado posterior

### HA-08 — Estados limitados a conteo

Estado: MITIGADO_ABIERTO | Severidad: No recuperada | Integridad: ID-03

Tratamiento: Validación por siete dominios; pruebas PT-D54 PT-D56; contraste local PASS

Responsable: MET-01.2 / revisión futura

Evidencia: EXP02_resolucion.csv; MET-01.4-A_original.txt para estado posterior

### HA-09 — Repetición de observaciones

Estado: MITIGADO_ABIERTO | Severidad: No recuperada | Integridad: ID-03

Tratamiento: Clave de encuentro y contexto homogéneo; pruebas PT-D54; contraste local PASS

Responsable: MET-01.2 / revisión futura

Evidencia: EXP02_resolucion.csv; MET-01.4-A_original.txt para estado posterior

### HA-10 — Exposición nula

Estado: DIFERIDO | Severidad: No recuperada | Integridad: ID-03

Tratamiento: Intensidad conjunta UNVERIFIED sin descartar registros; pruebas PT-D38; contraste local PASS

Responsable: MET-01.5

Evidencia: EXP02_resolucion.csv; MET-01.4-A_original.txt para estado posterior

### HA-11 — Inventario parcial

Estado: CERRADO_REPORTADO | Severidad: Alta | Integridad: ID-03

Tratamiento: 82 salidas reconciliadas; pruebas PT-D31 PT-D32 PT-D48; contraste local PASS

Responsable: MET-01.3-D2 (histórico)

Evidencia: EXP02_resolucion.csv; MET-01.4-A_original.txt para estado posterior

### HA-12 — Retardo cero rechazado

Estado: CERRADO_REPORTADO | Severidad: Baja | Integridad: ID-03

Tratamiento: Validación de k desde cero; pruebas PT-D44; contraste local PASS

Responsable: MET-01.3-D2 (histórico)

Evidencia: EXP02_resolucion.csv; MET-01.4-A_original.txt para estado posterior

### HA-13 — Eje único restrictivo

Estado: CERRADO_REPORTADO | Severidad: Media | Integridad: ID-03

Tratamiento: Reglas propias de pendiente ventanas y autocorrelación; pruebas PT-D45 PT-D46 EX-D11; contraste local PASS

Responsable: MET-01.3-D2 (histórico)

Evidencia: EXP02_resolucion.csv; MET-01.4-A_original.txt para estado posterior

### HA-14 — Funciones ausentes del perfil

Estado: CERRADO_REPORTADO | Severidad: Media | Integridad: ID-03

Tratamiento: Selección CORE FULL CUSTOM y diez diagnósticos; pruebas PT-D47 PT-D48 PT-D49 PT-D50 PT-D57 PT-D58 PT-D59 EX-D10; contraste local PASS

Responsable: MET-01.3-D2 (histórico)

Evidencia: EXP02_resolucion.csv; MET-01.4-A_original.txt para estado posterior

### HA-15 — Medición parcial

Estado: CERRADO_REPORTADO | Severidad: Media | Integridad: ID-03

Tratamiento: Constructor real y recuento de estados; pruebas EX-D15; contraste local PASS

Responsable: MET-01.3-D2 (histórico)

Evidencia: EXP02_resolucion.csv; MET-01.4-A_original.txt para estado posterior

### HA-16 — Marco derivado de recibidas

Estado: CERRADO_REPORTADO | Severidad: Media | Integridad: ID-03

Tratamiento: Marco explícito y denominadores separados; pruebas PT-D51 PT-D52 PT-D53 PT-D54; contraste local PASS

Responsable: MET-01.3-D2 (histórico)

Evidencia: EXP02_resolucion.csv; MET-01.4-A_original.txt para estado posterior

### HA-17 — Aplicabilidad agregada

Estado: CERRADO_REPORTADO | Severidad: Media | Integridad: ID-03

Tratamiento: Matrices descriptiva diagnóstica y técnica; pruebas PT-D55 PT-D56; contraste local PASS

Responsable: MET-01.3-D2 (histórico)

Evidencia: EXP02_resolucion.csv; MET-01.4-A_original.txt para estado posterior

### HA-18 — Resultado mixto de cuantiles con estado global VALID y componente INVALID

Estado: DIFERIDO | Severidad: Media | Integridad: ID-04

Tratamiento: Definir propagación de estados sin ocultar invalidez

Responsable: MET-01.12

Evidencia: MET-01.4-A_original.txt §15; detalle HA-18 según resumen D2

### HA-19 — Índice temporal ausente provoca excepción no controlada

Estado: ABIERTO_ASIGNADO | Severidad: Media | Integridad: ID-03

Tratamiento: Ausente INCOMPLETE; incompatible INVALID; bloquear solo procedimiento afectado

Responsable: MET-01.4

Evidencia: MET-01.4-A_original.txt §15; detalle HA-18 según resumen D2

### HA-20 — Eje inválido aceptado y discontinuidad calendario tratada como consecutiva

Estado: ABIERTO_ASIGNADO | Severidad: Media | Integridad: ID-03

Tratamiento: Separar aparición, encuentro y calendario; rechazar eje desconocido

Responsable: MET-01.4

Evidencia: MET-01.4-A_original.txt §15; detalle HA-18 según resumen D2

### HA-21 — Cobertura acumulada confunde marco esperado y recibido

Estado: ABIERTO_ASIGNADO | Severidad: Media | Integridad: ID-03

Tratamiento: Preservar posiciones; distinguir 2/3 esperado de 2/2 recibido

Responsable: MET-01.4

Evidencia: MET-01.4-A_original.txt §15; detalle HA-18 según resumen D2

### HD-01 — Normas completas ausentes localmente

Estado: ABIERTO | Severidad: Alta | Integridad: ID-03

Tratamiento: Recuperar o reformular con aprobación; mantener bloqueo MET-01.4-C

Responsable: SGC-01.8/09 y recuperación normativa

Evidencia: SGC-01.2_pendientes.md; aprobación SGC-01.1-D visible

### HD-02 — Actas de aprobación ausentes

Estado: ABIERTO | Severidad: Alta | Integridad: ID-03

Tratamiento: Recuperar actas; no fabricar ni ratificar automáticamente

Responsable: SGC-01.8/09

Evidencia: SGC-01.2_pendientes.md; aprobación SGC-01.1-D visible

### HD-03 — 459 registros con originalidad pendiente

Estado: ABIERTO | Severidad: Media | Integridad: ID-03

Tratamiento: Contrastar procedencia e identidad

Responsable: SGC-01.9

Evidencia: SGC-01.2_pendientes.md; aprobación SGC-01.1-D visible

### HD-04 — 49 nombres con contenido diferente

Estado: ABIERTO | Severidad: Media | Integridad: ID-03

Tratamiento: Resolver precedencia sin sobrescritura

Responsable: SGC-01.9

Evidencia: SGC-01.2_pendientes.md; aprobación SGC-01.1-D visible

### HD-05 — Referencias sin resolución semántica garantizada

Estado: ABIERTO | Severidad: Media | Integridad: ID-03

Tratamiento: Comprobar destinos y significado

Responsable: SGC-01.9

Evidencia: SGC-01.2_pendientes.md; aprobación SGC-01.1-D visible

### HD-06 — Hallazgos históricos incompletos

Estado: ABIERTO | Severidad: Alta | Integridad: ID-03

Tratamiento: Recuperar dictámenes y actualizar registro

Responsable: SGC-01.7/09

Evidencia: SGC-01.2_pendientes.md; aprobación SGC-01.1-D visible

### HD-07 — Persistencia entre asistentes no implementada

Estado: ABIERTO | Severidad: Alta | Integridad: ID-03

Tratamiento: Instalar base y probar recuperación

Responsable: SGC-01.8/10

Evidencia: SGC-01.2_pendientes.md; aprobación SGC-01.1-D visible

### HD-08 — Verificación física y restricciones no observables directamente

Estado: ABIERTO | Severidad: Baja | Integridad: ID-03

Tratamiento: Verificar localmente y declarar límites

Responsable: SGC-01.9/10

Evidencia: SGC-01.2_pendientes.md; aprobación SGC-01.1-D visible

## Política de cierre

Requiere evidencia reproducible, contraste independiente cuando corresponda y aprobación explícita. Registrar transición, versión, fuente, limitaciones y responsable; conservar antecedentes. Una mitigación local no cierra el defecto de origen. No ejecutar MET-01.4-C hasta recuperar o aprobar especificación y protocolo completos.

## Recuentos

{'ABIERTO': 16, 'ESTADO_NO_VERIFICADO': 6, 'MITIGADO_ABIERTO': 3, 'DIFERIDO': 2, 'CERRADO_REPORTADO': 7, 'ABIERTO_ASIGNADO': 3}


## Adiciones vigentes 0.3.0 reconciliada

### HD-09 — Estructura anidada preexistente que bloqueó instalación

Estado: CERRADO_VERIFICADO | Severidad: alta operativa | Integridad: ID-03

Tratamiento: Instalación limpia con respaldo

Responsable: SGC-01.9-EXP-02

Evidencia: audits/SGC-01.9/ACTAS.md SGC-01.9-D/D2 y audits/SGC-01.9/SGC-01.9-EXP-02_evidencias_auditoria.zip

### HD-10 — Referencia secundaria MET-01.4-A sin resolución explícita

Estado: ABIERTO | Severidad: baja | Integridad: ID-03

Tratamiento: Documentar equivalencia

Responsable: SGC-01.9 actualización documental

Evidencia: audits/SGC-01.9/ACTAS.md SGC-01.9-D y audits/SGC-01.9/SGC-01.9_evidencias_auditoria.zip

### HD-11 — Referencias personales requieren revisión antes de sincronizar

Estado: ABIERTO | Severidad: media | Integridad: ID-03

Tratamiento: Revisar privacidad y derechos

Responsable: SGC-01.10.2

Evidencia: audits/SGC-01.9/ACTAS.md SGC-01.9-D y audits/SGC-01.9/SGC-01.9_evidencias_auditoria.zip

### HD-12 — Referencias históricas y ambigüedades pendientes de resolución semántica

Estado: ABIERTO | Severidad: media | Integridad: ID-03

Tratamiento: Seguimiento vinculado HD-04/05 sin doble contabilización del problema

Responsable: seguimiento HD-04/05

Evidencia: audits/SGC-01.9/ACTAS.md SGC-01.9-D y audits/SGC-01.9/SGC-01.9_evidencias_auditoria.zip
