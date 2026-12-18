# MET-01.9 — contexto táctico cuantitativo

Python local y biblioteca estándar. En PowerShell, desde el directorio extraído:

```powershell
py -B demo/demo_CT.py
py -B ensayar_v3.py
py -B integracion.py
py -B detectar.py
py -B verificar.py
```

API en demo/contexto_tactico.py. profile(team, objective, samples, policy), matchup(objective, team_profile, rival_profile, relative=False), evaluate_context(objective, base, context, candidate, policy=None, queries=()) y Facade().evaluate(action=..., **args). La entrada de ejemplo está en demo/entrada_CT.json. Se conservan los motores MP, MI y CM acreditados en demo.

samples se indexa por variable canónica. Cada muestra declara frame, rows, available y convention. Las filas conservan identidad histórica id, producer, end, available, meta_time, revision, source, contrato, variable, estado, valor y weight. La base temporal de posesión y los componentes de razones requieren acreditaciones específicas. No se debe interpretar T03 como probabilidad.

context contiene team_samples, rival_samples y, para instancia individual, scenario hipotético acreditado. candidate.effect especifica identidad, familia, variable, unidad, estimando, feature, feature_scope, etapa, disponibilidad, acreditación y revisión explícita de linaje. kind=linear requiere beta, unidad inversa, referencia y intervalo sobre el descriptor; kind=external exige factor positivo explícitamente acreditado para el contexto. candidate.probability declara por rama los modelos MP01/02; la rama contextual requiere estimand y effect_id, y r explícito para NB2 no degenerada.

El puente crea de forma interna la fuente sintética derivada de CT, con identidad de materialización del ajuste, objetivo, versión, escala y decisión efectiva. La salida incluye estimaciones base y ajustada, trazabilidad, probabilidades y diferencias de sensibilidad cuando modelos, parámetros y consultas son compatibles. La muestra histórica, hipótesis de contexto y efecto se conservan de forma diferenciada.
