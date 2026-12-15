# INV-04.1 · Integración de StatsHub MCP con Python

14 de diciembre de 2026 · Windows · Auditoría sin tráfico a StatsHub

## Resumen ejecutivo

Recomiendo que Python reciba y guarde los resultados mediante el SDK MCP. El cliente 0.1.1 ya prepara una sesión y enumera herramientas, pero termina sin invocarlas. Se comprobó localmente que un resultado sintético del SDK puede conservarse en JSON y recuperarse desde SQLite en memoria.

Hay una segunda vía oficial. Un programa puede comunicarse con Codex App Server y solicitar una llamada MCP [2, 3]. Queda por comprobar la integración en la versión y el hilo concretos. Ninguna prueba acreditó la conservación de los bytes originales del proveedor.

## Inventario del entorno

Directorio confirmado en C:\Users\pc\StatsHub-MCP. Windows AMD64, Python 3.15.3 desde .venv\Scripts\python.exe con prefijo del entorno virtual. Git 2.42.0.windows.2 disponible. No apareció .git en la raíz, por lo que se usaron huellas SHA-256 para comprobar integridad. VS Code es contexto declarado, sin verificación de la aplicación.

- La raíz inicial contiene .qodo, .venv, __pycache__, .gitignore, requirements.txt, main.py, src y tests.
- src contiene __init__.py, los cuatro módulos auditados y __pycache__. tests contiene test_auth_interfaces.py, test_connection.py, test_oauth_metadata.py y test_sdk_capabilities.py. Se listaron sin ejecutarlos.
- requirements.txt fija 38 distribuciones. Todas coinciden por nombre y versión con importlib.metadata, incluidas mcp y mcp-types 2.3.0, httpx2 y httpcore2 2.18.1 y pydantic 2.14.4. El inventario íntegro figura en resultados.json. Esta comparación permite paquetes adicionales y no resuelve conflictos transitivos.

## Arquitectura actual y auditoría del código

1. **main.py** anuncia 0.1.1 y ejecuta main mediante asyncio. Espera run_client. Captura cancelación manual e informa excepciones con salida 1, recorre grupos anidados y muestra tipo, atributo cuando corresponde y ubicación de cada marco. Omite el mensaje general, lo que reduce información diagnóstica. La cancelación manual no fija un código de fallo.
2. **src/auth.py** construye OAuthClientProvider con almacenamiento nuevo, cliente nativo público, retorno local, permisos statshub:read, código de autorización y renovación. Delega el protocolo al SDK. Declara software_version 0.1.0, discrepante con la versión anunciada. El código de la aplicación por sí solo no certifica el registro ni la renovación.
3. **src/callback_server.py** inicia HTTPServer en 127.0.0.1 con puerto asignado por el sistema e hilo daemon. Antes de abrir el navegador exige HTTPS, dominio y ruta de autorización previstos, state y método S256. En /callback compara state con hmac.compare_digest, procesa rechazo o código y pasa iss opcional al SDK. Suprime el registro HTTP y marca las respuestas no-store. La cola admite un elemento, devuelve 409 si está llena y la espera vence a los 180 s. Al salir detiene y cierra el servidor y espera hasta 5 s por el hilo.
4. **src/storage.py** conserva OAuthToken e información de cliente en memoria mediante métodos asíncronos. Registra recepción, disponibilidad de renovación y duración declarada sin imprimir los valores de los tokens. No reutiliza el estado entre procesos. Recibir un refresh token no demuestra su utilización.
5. **src/client.py** anida el servidor local, AsyncClient de httpx2, streamable_http_client y ClientSession. Desactiva redirecciones HTTP automáticas. Configura 60 s generales, 15 de conexión y 300 de lectura HTTP y MCP. initialize obtiene metadatos por nombres alternativos. list_tools acumula páginas con PaginatedRequestParams, admite next_cursor o nextCursor, termina con cursor vacío y rechaza campos desconocidos o cursores repetidos. Imprime nombres, recuentos e indicadores. Los contextos gestionan la salida y los errores se propagan. No devuelve el catálogo, no llama a call_tool y no guarda resultados. El cero mostrado es literal, sin contador.
6. **requirements.txt** se decodificó como UTF-16 tras un error UTF-8 en el primer byte. Los lectores que asumen UTF-8 pueden fallar.
7. **.gitignore** excluye entorno, cachés, archivos de entorno salvo ejemplo, carpetas de credenciales, datos y registros, bases locales y determinados JSON. Otros JSON de research pueden incluirse en Git. Aquí solo se escribió información técnica y sintética.

**Antecedente aportado, sin repetir**. El usuario informó registro dinámico, navegador, ambos tokens, 3600 s, servidor 1.0.0, protocolo 2025-11-25, 30 herramientas, cierre correcto y cero consultas en la validación previa. No se verificó su vigencia.

## Capacidades de Codex y matriz de evidencia

D indica documentación oficial, V verificación local, H propuesta de ingeniería y ND ausencia de demostración en esta sesión.

| Capacidad | Evidencia | Alcance |
|---|---|---|
| 1. MCP remoto | D [1] | Configuración por URL. Conexión específica ND. |
| 2. Streamable HTTP | D [1], V parcial | Transporte admitido. Se importó el cliente Python sin abrir conexión. |
| 3. OAuth 2.0 | D [1, 5] | OAuth para MCP con mecanismos de la familia 2.0. La revisión MCP usa el perfil 2.1. Compatibilidad con cualquier flujo 2.0 y negociación concreta ND. |
| 4. Registro dinámico | D [1, 5] | Codex admite DCR y CIMD. La selección depende del servidor y configuración. |
| 5. Ejecutar herramientas | D [2, 4] | mcpServer/tool/call para un servidor configurado en el hilo. Ninguna ejecución remota en esta auditoría. |
| 6. Respuesta completa | D [3], ND para integridad total | La respuesta directa tipada incluye content y opcionalmente structuredContent, isError y _meta. No hay evidencia de identidad byte a byte, extensiones arbitrarias o ausencia de recortes. |
| 7. Transferencia a Python | D [2], H | Un cliente Python podría leer JSONL por stdio y correlacionar solicitudes. Entrega automática desde esta conversación a un script ND. |
| 8. JSON y SQLite | V parcial | Serialización programática sintética a archivo y SQLite en memoria. Flujo desde Codex y reapertura de base en disco ND. |
| 9. Interfaz oficial | D [2, 3] | App Server ofrece llamada directa y elementos mcpToolCall con result o error potencialmente nulos. No se asume equivalencia entre evento y respuesta directa. |
| 10. Roles | D [1–4], V parcial | Como cliente, Codex administra la conexión. Como agente puede editar y ejecutar un cliente independiente que controla la sesión, validación y destino. Solo se ejercitó la ejecución local sin conexión. |

### Dos rutas de integración

**Python independiente**. En una versión futura, dentro de la sesión inicializada, el programa podría invocar ClientSession.call_tool, separar fallos de protocolo y resultados isError, guardar el modelo serializado por alias y luego normalizar. El SDK ya expone el método. Un modelo analizado tampoco equivale al sobre JSON-RPC original. Evitar contar dos veces datos replicados en texto y structuredContent [4].

**Codex como cliente**. Una aplicación podría iniciar App Server, inicializar el protocolo, obtener un hilo con servidor configurado y consumir la respuesta por identificador. El enlace local usa mensajes JSON por línea y omite la cabecera jsonrpc [2]. El enlace al proveedor es independiente. Esta opción exige comprobar el esquema de la compilación y los permisos del hilo. No se inició App Server ni se inspeccionó configuración privada.

## Evidencias experimentales

- PowerShell ejecutó Get-Location, Get-ChildItem, git --version, Get-Content, Get-FileHash y New-Item -ItemType Directory research/INV-04.1. La primera ejecución de .venv\Scripts\python.exe -B -V falló por acceso denegado al Python base. Con autorización fuera del sandbox se obtuvo sys.version mediante -B -c y se ejecutaron pruebas por entrada estándar con -B -. La opción -B evitó generar bytecode.
- compile en memoria aceptó los cinco módulos, incluido main.py sin ejecutarlo. Se importaron mcp, httpx2 y src.client con sus dependencias. Las siete huellas iniciales coincidieron con las calculadas por Python.
- Se creó resultados.json con un objeto vacío, se releyó, se reemplazó con los resultados y se verificó igualdad tras decodificarlo. Esto comprueba creación, lectura y modificación en el directorio autorizado.
- Se construyó CallToolResult mediante model_validate con texto, arreglo de enteros y nulo, indicador de éxito y metadatos ficticios. model_dump_json con by_alias=True y exclude_unset=True conservó el objeto al decodificar. Se insertó la cadena mediante parámetro en SQLite :memory:, se confirmó la transacción y se verificó igualdad tras SELECT. La muestra se incluye en resultados.json.
- Cero acciones dirigidas a StatsHub, consultas, registros o solicitudes de tokens durante la auditoría, según las operaciones ejecutadas. Sin captura de tráfico, lectura de credenciales, instalación, cambios globales, commits ni publicación.

## Limitaciones y riesgos

La muestra pequeña no cubre respuestas grandes, recursos binarios, esquemas variables ni errores del proveedor. El almacenamiento volátil puede exigir nueva autorización en otra ejecución. La lista de cursores detecta ciclos, pero una secuencia ilimitada de cursores distintos puede consumir memoria. El dominio y ruta fijos requieren revisión si cambia el proveedor. Los diagnósticos revelan rutas locales. El contador literal puede quedar obsoleto al ampliar el cliente. Un archivo ignorado por Git sigue necesitando controles de acceso.

## Fuentes

La numeración remite a [fuentes.md](fuentes.md). Las versiones y huellas están en [resultados.json](resultados.json).

## Conclusiones y recomendaciones para la siguiente fase

La ejecución local y la persistencia JSON sintética quedan demostradas. App Server ofrece acceso programático documentado a campos MCP. La transferencia real desde StatsHub hasta Python sigue pendiente.

1. Crear un banco de pruebas separado con un servidor simulado y datos conocidos. Probar texto, estructura, errores, varias páginas, duplicados y tamaños crecientes. Comparar campos y tipos contra el original sintético.
2. Priorizar el SDK Python. Comprobar reapertura de SQLite en disco, transacciones e idempotencia. Registrar versión, herramienta, fecha, estado y recuento efectivo. Excluir material de autenticación y revisar metadatos antes de persistir.
3. Si se requiere reutilizar una conexión de Codex, repetir la misma batería con App Server aislado y comparar la respuesta directa con los eventos. Exigir igualdad semántica y detección explícita de pérdidas antes de elegir esa vía.
4. Reservar cualquier prueba con el proveedor para una fase autorizada. Corregir la discrepancia de versiones y acordar la codificación de dependencias en una revisión posterior sin alterar 0.1.1.
