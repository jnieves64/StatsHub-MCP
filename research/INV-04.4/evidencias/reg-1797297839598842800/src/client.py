
import httpx2

from mcp import ClientSession
from mcp.types import PaginatedRequestParams

from mcp.client.streamable_http import (
    streamable_http_client
)

from .auth import MCP_URL, create_auth_provider
from .callback_server import OAuthCallbackServer


async def run_client():

    with OAuthCallbackServer() as callback_server:

        provider, storage = create_auth_provider(
            callback_server
        )

        timeout = httpx2.Timeout(
            60.0,
            connect=15.0,
            read=300.0
        )

        async with httpx2.AsyncClient(
            auth=provider,
            timeout=timeout,
            follow_redirects=False
        ) as http_client:

            print("[MCP] Conectando con StatsHub...")

            async with streamable_http_client(
                MCP_URL,
                http_client=http_client
            ) as (read_stream, write_stream):

                async with ClientSession(
                    read_stream,
                    write_stream,
                    read_timeout_seconds=300.0
                ) as session:

                    print("[MCP] Inicializando sesion...")

                    initialization = await session.initialize()

                    
                    print("\n[MCP] SESION INICIALIZADA")

                    print("\n[DIAGNOSTICO] Tipo de respuesta:")
                    print(type(initialization).__name__)

                    print("\n[DIAGNOSTICO] Campos disponibles:")

                    for field_name in type(initialization).model_fields:
                        print(f"  - {field_name}")

                    print("\n[DIAGNOSTICO] Informacion del servidor:")

                    server_info = getattr(
                        initialization,
                        "server_info",
                        None
                    )

                    if server_info is None:
                        server_info = getattr(
                            initialization,
                            "serverInfo",
                            None
                        )

                    if server_info is not None:
                        print("Servidor:", server_info.name)
                        print("Version del servidor:", server_info.version)
                    else:
                        print("Informacion del servidor no identificada.")

                    protocol_version = getattr(
                        initialization,
                        "protocol_version",
                        None
                    )

                    if protocol_version is None:
                        protocol_version = getattr(
                            initialization,
                            "protocolVersion",
                            None
                        )

                    print("Version del protocolo:", protocol_version)


                    print("\n[MCP] Enumerando herramientas...")

                    tools = []
                    cursor = None
                    seen_cursors = set()

                    while True:

                        params = (
                            PaginatedRequestParams(cursor=cursor)
                            if cursor else None
                        )

                        result = await session.list_tools(
                            params=params
                        )

                        tools.extend(result.tools)

                        
                        # Identificar los campos reales de la respuesta.
                        fields = type(result).model_fields

                        print("\n[DIAGNOSTICO] Campos de ListToolsResult:")
                        print(", ".join(fields))

                        print(
                            "[MCP] Herramientas recibidas en esta pagina:",
                            len(result.tools)
                        )

                        # Compatibilidad entre convenciones del SDK.
                        if "next_cursor" in fields:
                            cursor = result.next_cursor

                        elif "nextCursor" in fields:
                            cursor = result.nextCursor

                        else:
                            raise RuntimeError(
                                "No se pudo identificar el campo de paginacion."
                            )

                        print("[MCP] Existe otra pagina:", bool(cursor))


                        if not cursor:
                            break

                        if cursor in seen_cursors:
                            raise RuntimeError(
                                "Cursor de paginacion repetido."
                            )

                        seen_cursors.add(cursor)

                    print("\n" + "=" * 65)
                    print("HERRAMIENTAS DISPONIBLES")
                    print("=" * 65)

                    for index, tool in enumerate(tools, 1):
                        print(f"{index:02d}. {tool.name}")

                    print("\nTotal de herramientas:", len(tools))

                    tokens = await storage.get_tokens()

                    print("\n" + "=" * 65)
                    print("RESUMEN DE AUTENTICACION")
                    print("=" * 65)

                    print(
                        "Cliente registrado:",
                        bool(await storage.get_client_info())
                    )

                    print(
                        "Access token recibido:",
                        bool(tokens and tokens.access_token)
                    )

                    print(
                        "Refresh token recibido:",
                        bool(tokens and tokens.refresh_token)
                    )

                    print(
                        "Sesion MCP inicializada: True"
                    )

                    print(
                        "Herramientas enumeradas:",
                        len(tools)
                    )

                    print(
                        "Consultas estadisticas ejecutadas: 0"
                    )
