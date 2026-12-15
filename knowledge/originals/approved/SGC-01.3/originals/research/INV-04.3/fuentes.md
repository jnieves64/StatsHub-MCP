# Fuentes y procedencia

Investigación exclusivamente local. Se usaron el código estable y los informes, scripts, versiones, fixtures y evidencias de [INV-04.1](../INV-04.1/) e [INV-04.2](../INV-04.2/). No se realizaron consultas externas.

El entorno aportó ClientSession.call_tool, streamable_http_client, httpx2, sqlite3, hashlib y json. Las validaciones se basan en los procesos y archivos locales enlazados en la matriz. El protocolo del simulador sigue el patrón ya validado en INV-04.2. Sus [referencias MCP](../INV-04.2/fuentes.md) son antecedentes documentales. Las políticas de cuotas, reintentos, vigencia y parches pertenecen al experimento.

El manifiesto inicial de PowerShell es evidencias/inicial.json. Cada batería registra before.json y after.json. server.jsonl acredita la recepción de herramientas en el simulador. Los archivos process-*.json incluyen PID, códigos de salida y salida capturada. Los snapshot-*.json incluyen estados de la base examinados por el lector.
