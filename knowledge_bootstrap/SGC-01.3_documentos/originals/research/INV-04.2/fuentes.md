# Fuentes · INV-04.2

Consulta del 14 de diciembre de 2026, Bogotá. Revisión correspondiente al protocolo negociado con el simulador.

- [MCP · Transports](https://modelcontextprotocol.io/specification/2025-11-25/basic/transports). Streamable HTTP, POST y respuestas JSON.
- [MCP · Tools](https://modelcontextprotocol.io/specification/2025-11-25/server/tools). Listado, invocación, contenido y clases de error.
- [MCP · Pagination](https://modelcontextprotocol.io/specification/2025-11-25/server/utilities/pagination). Cursor del catálogo.

Evidencia primaria local. Se revisaron los tres entregables de [INV-04.1](../INV-04.1/), las firmas instaladas de streamable_http_client, ClientSession.call_tool, ClientSession.list_tools y httpx2.AsyncClient, los campos de CallToolResult y el código de MCPError mediante inspect. Los resultados experimentales proceden del [banco](scripts/banco.py) y sus [evidencias](evidencias/). Las referencias web no intervienen en la ejecución.
