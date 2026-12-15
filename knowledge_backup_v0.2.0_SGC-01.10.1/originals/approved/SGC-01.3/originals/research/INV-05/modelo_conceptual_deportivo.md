# Modelo deportivo preliminar

Este vocabulario interno organiza preguntas y relaciones. No describe campos ni herramientas confirmadas de StatsHub. No constituye DDL ni un mapeo físico.

```mermaid
erDiagram
    PROVEEDOR ||--o{ FUENTE : origina
    FUENTE }o--o{ VERSION : sustenta
    COMPETICION ||--o{ EDICION : comprende
    TEMPORADA ||--o{ EDICION : contextualiza
    EDICION ||--o{ ENCUENTRO : incluye
    ENCUENTRO ||--o{ LADO : enfrenta
    EQUIPO ||--o{ LADO : representa
    LADO ||--o{ ALINEACION : registra
    LADO ||--o{ PARTICIPACION : incluye
    JUGADOR ||--o{ PARTICIPACION : realiza
    ALINEACION }o--o{ JUGADOR : declara
    LADO ||--o{ MEDIDA_COLECTIVA : observa
    PARTICIPACION ||--o{ MEDIDA_INDIVIDUAL : observa
    ENCUENTRO ||--o{ MEDIDA_PARTIDO : observa
    VERSION }o--|| CONTEXTO_TEMPORAL : delimita
```

Cada hecho o vínculo debe admitir revisiones con su propio contexto temporal y referencias de fuente. Las cardinalidades son orientativas. Conservar relaciones desconocidas como tales. La edición vincula competición y temporada sin deducir esta última exclusivamente del año. El lado de un encuentro expresa el vínculo equipo-partido con rol de local, visitante, neutral o desconocido. Identificar al rival a partir de vínculos verificados.

| Grano de observación | Identidad conceptual | Precaución |
|---|---|---|
| Encuentro | Partido, intervalo y concepto | Distinguir programado, aplazado, terminado y corregido cuando se conozcan. |
| Colectivo | Lado, segmento y concepto | Evitar sumar totales y periodos solapados. |
| Individual | Jugador, equipo en ese encuentro, segmento y concepto | No inferir club histórico a partir de afiliación actual. |
| Alineación | Lado, instante y versión de la lista | Una convocatoria o previsión no acredita participación. |
| Participación | Jugador y lado, con intervalos o roles si existen | Distinguir titular, suplente, no participante y desconocido. Un cambio de posición puede requerir tramos. |

Identidad externa con ámbito de proveedor y clase. Referencia interna estable y tabla conceptual de equivalencias revisables con prueba, vigencia y conflictos. Prohibir uniones por nombre solamente. Una medida requiere concepto, unidad, grano, periodo, estado de presencia, definición de origen y revisión. No mezclar métricas homónimas de definiciones distintas.

**Ejemplo abstracto.** Una respuesta completa contiene una medida igual a 0. Cuenta como observación conocida. Una corrección con nulo explícito registra una nueva revisión sin valor conocido. Si un parche omite la medida, conservar la revisión previa y la ausencia en esa fuente. Si se desconoce la semántica de parche frente a reemplazo, suspender la fusión automática. Un valor inválido se aísla y se distingue de no aplicable, no observado y dato ausente. No completar huecos con cero.

El contexto temporal diferencia fecha efectiva, periodo de juego, fecha de disponibilidad acreditada, recepción local y revisión. Conservar zona original y UTC cuando sea posible. Un filtro debe expresar competición y edición, localía, rival, titularidad, posición desempeñada, minutos y corte. Un filtro sobre dato desconocido devuelve indeterminación y queda contabilizado en la cobertura.

## Pendiente de evidencia real

Validar identificadores estables, granularidad individual y colectiva, fuente de titularidad, tiempo añadido y prórroga, unidades y redondeo, estados y correcciones, definiciones por competición, zonas horarias, alineaciones provisionales, claves compartidas, paginación, duplicación textual y estructurada, valor de nulos y omisiones. Sin esa evidencia no fijar claves definitivas, equivalencias ni políticas de actualización.
