
import inspect
from typing import get_origin, get_args

import httpx2

from mcp.client.auth import (
    AuthorizationCodeResult,
    TokenStorage,
    OAuthClientProvider
)

from mcp.client.streamable_http import (
    TransportStreams,
    streamable_http_client
)


def safe_signature(obj):
    try:
        print(inspect.signature(obj))
    except (TypeError, ValueError) as error:
        print(f"Firma no disponible: {error}")


def safe_source(obj):
    try:
        print(inspect.getsource(obj))
    except (TypeError, OSError) as error:
        print(f"Codigo fuente no disponible: {error}")


def safe_doc(obj):
    try:
        print(inspect.getdoc(obj) or "Sin documentacion")
    except Exception as error:
        print(f"Documentacion no disponible: {error}")


def section(title):
    print("\n" + "=" * 65)
    print(title)
    print("=" * 65)


def main():

    print("INSPECCION ESPECIFICA DE AUTENTICACION - V2")

    section("1. AuthorizationCodeResult")

    safe_signature(AuthorizationCodeResult)
    safe_source(AuthorizationCodeResult)

    section("2. TokenStorage")

    safe_source(TokenStorage)

    section("3. TransportStreams")

    print(f"Representacion: {TransportStreams}")
    print(f"Tipo: {type(TransportStreams)}")
    print(f"Origen: {get_origin(TransportStreams)}")
    print(f"Argumentos: {get_args(TransportStreams)}")

    section("4. HTTPX2 AsyncClient")

    safe_signature(httpx2.AsyncClient)

    section("5. OAuthClientProvider")

    safe_signature(OAuthClientProvider)
    safe_doc(OAuthClientProvider)

    section("6. Streamable HTTP")

    safe_signature(streamable_http_client)
    safe_doc(streamable_http_client)

    print("\nImplementacion del transporte:")
    safe_source(streamable_http_client)

    section("INSPECCION FINALIZADA")


if __name__ == "__main__":
    main()
