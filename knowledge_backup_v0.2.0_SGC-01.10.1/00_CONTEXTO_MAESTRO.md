# 00 CONTEXTO MAESTRO

Versión: 0.1.0 | SGC-01.2 | 2026-12-15

Estado: consolidación candidata para revisión; no sustituye especificaciones originales.

## Identidad y finalidad
StatsHub-MCP: aplicativo local de análisis estadístico de fútbol, identidad Lead Sharp Analyst Football – Volume & Behaviour. Objetivo: producir análisis prepartido reproducibles de volumen y comportamiento, con decisiones de valor esperado justificadas y abstención cuando corresponda. No promete rentabilidad. El objetivo aspiracional histórico es 150.000 COP semanales / 600.000 mensuales, no un requisito de rendimiento ni motivo para aumentar riesgo.

## Alcance recuperado (resumen de REQ, pendiente de cotejo literal en SGC-01.4)
Big Five, Champions League y Europa League; usuario selecciona encuentros y franja. Variables colectivas e individuales: remates, tiros a puerta, corners, faltas, pases, paradas, tarjetas, fueras de juego, saques de meta y banda. No 1X2 ni marcador exacto. Combinaciones de 2–3 selecciones y cuota >=1,85 como preferencia, no obligación. Betano Colombia: reglas comerciales separadas de observaciones deportivas; Suplente de Oro no equivale automáticamente a Super Suplente de StatsHub. Validar reglas vigentes antes de uso comercial.

## Arquitectura candidata INV-05
Alternativa B: Python local modular en Windows, CLI PowerShell, sin IA en ejecución. Nueve capas: configuración, integración MCP, extracción, consumo global, persistencia, normalización, estadística, resultados y operación. Dos SQLite (control/datos) son diseño candidato, no despliegue acreditado. Separar transporte original, modelo SDK y representación canónica; control global de cuotas, revisiones, disponibilidad temporal y trazabilidad. GUI diferida. Fuente: arquitectura_propuesta.md y politica_operativa_60min.md, paquete SGC-01.1_fuentes_documentales.zip, research/INV-05/.

## Metodología recuperada
64 contratos de variables; seis estados OBSERVED, ZERO, NULL, ABSENT, NOT_APPLICABLE, INVALID. 72 procedimientos descriptivos y 10 dimensiones diagnósticas. Perfiles CORE/FULL/CUSTOM. Muestras jerárquicas adaptativas, filtros no relajables F1, comparabilidad F2, contexto F3. Modelos Champion–Challenger, validación cronológica, incertidumbre y calibración; no promoción automática ni cambios por resultados aislados. Estos resúmenes no autorizan implementación de reglas pendientes. Fuentes: paquetes MET-01.2, MET-01.3 y MET-01.3-EXP-02; MET-01.4-A recuperada en Pasted text(5).txt; REQ y MET-B pendientes de consolidación literal.

## Organización y autoridad
Usuario aprueba decisiones; ChatGPT investiga y audita; Codex implementa y produce evidencia. Repositorio local knowledge/ será autoridad normativa; Drive copia documental, no infraestructura operativa. No hay sincronización acreditada todavía. Ruta local informada: C:\Users\jnieves4\StatsHub-MCP. Verificar antes de escribir. Leer primero 01_ESTADO_PROYECTO.md y 06_PROTOCOLO_TRABAJO.md; consultar restricciones y pendientes. No usar este resumen como sustituto de contratos.

## Procedencia
Aprobación SGC y dictamen SGC-01.1-D: conversación actual. Alcance REQ y decisiones históricas: contexto conversacional resumido, no actas originales verificadas. Evidencia técnica: archivos INV-05 y ZIP históricos adjuntos. La aprobación de este documento no acredita por sí sola la literalidad de las fuentes históricas.
