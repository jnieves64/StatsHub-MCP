
import json
import urllib.request
import urllib.error

MCP_URL = "https://www.statshub.com/mcp"


def test_endpoint(method, payload=None):
    print("\n" + "=" * 65)
    print(f"METODO: {method}")
    print(f"URL: {MCP_URL}")
    print("=" * 65)

    headers = {
        "Accept": "application/json, text/event-stream",
        "User-Agent": "StatsHub-MCP-Diagnostic/1.0"
    }

    data = None

    if payload is not None:
        headers["Content-Type"] = "application/json"
        data = json.dumps(payload).encode("utf-8")

    request = urllib.request.Request(
        MCP_URL,
        data=data,
        headers=headers,
        method=method
    )

    try:
        response = urllib.request.urlopen(
            request,
            timeout=15
        )

    except urllib.error.HTTPError as error:
        response = error

    except Exception as error:
        print(f"ERROR: {type(error).__name__}")
        print(f"DETALLE: {error}")
        return

    with response:
        print(f"STATUS CODE: {response.code}")
        print(f"URL FINAL: {response.geturl()}")

        print("\nCABECERAS:")

        relevant_headers = [
            "Content-Type",
            "WWW-Authenticate",
            "Allow",
            "Location",
            "MCP-Protocol-Version"
        ]

        for name in relevant_headers:
            value = response.headers.get(name)

            if value is not None:
                print(f"{name}: {value}")

        content_type = response.headers.get(
            "Content-Type", ""
        )

        print("\nRESPUESTA:")

        if "text/event-stream" in content_type:
            print("Flujo SSE detectado.")
            print("Lectura omitida para evitar una espera indefinida.")
        else:
            try:
                body = response.read(4000).decode(
                    "utf-8",
                    errors="replace"
                )
                print(body or "(Respuesta vacia)")
            except Exception as error:
                print(f"Error de lectura: {error}")


def main():
    print("DIAGNOSTICO DE CONEXION STATSHUB MCP")

    # Prueba 1: solicitud HTTP GET
    test_endpoint("GET")

    # Prueba 2: solicitud HTTP OPTIONS
    test_endpoint("OPTIONS")

    # Prueba 3: inicializacion del protocolo MCP
    initialize_payload = {
        "jsonrpc": "2.0",
        "id": 1,
        "method": "initialize",
        "params": {
            "protocolVersion": "2025-06-18",
            "capabilities": {},
            "clientInfo": {
                "name": "statshub-python-diagnostic",
                "version": "0.1.0"
            }
        }
    }

    test_endpoint("POST", initialize_payload)

    print("\n" + "=" * 65)
    print("DIAGNOSTICO FINALIZADO")
    print("=" * 65)


if __name__ == "__main__":
    main()
