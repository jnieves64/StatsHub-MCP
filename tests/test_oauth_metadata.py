
import json
import urllib.request
import urllib.error
from urllib.parse import urlsplit, urlunsplit


RESOURCE_METADATA_URL = (
    "https://www.statshub.com/"
    ".well-known/oauth-protected-resource/mcp"
)


def get_metadata(url):
    print("\n" + "=" * 70)
    print(f"URL: {url}")
    print("=" * 70)

    request = urllib.request.Request(
        url,
        headers={
            "Accept": "application/json",
            "User-Agent": "StatsHub-MCP-Diagnostic/1.0"
        },
        method="GET"
    )

    try:
        with urllib.request.urlopen(
            request,
            timeout=15
        ) as response:

            print(f"STATUS CODE: {response.status}")
            print(f"URL FINAL: {response.geturl()}")

            body = response.read().decode("utf-8")
            metadata = json.loads(body)

            print("\nMETADATOS:")
            print(json.dumps(
                metadata,
                indent=4,
                ensure_ascii=False
            ))

            return metadata

    except urllib.error.HTTPError as error:
        print(f"STATUS CODE: {error.code}")
        print(error.read(2000).decode(
            "utf-8",
            errors="replace"
        ))

    except Exception as error:
        print(f"ERROR: {type(error).__name__}")
        print(f"DETALLE: {error}")

    return None


def discover_authorization_server(issuer):
    parsed = urlsplit(issuer)
    issuer_path = parsed.path.rstrip("/")

    candidates = [
        urlunsplit((
            parsed.scheme,
            parsed.netloc,
            "/.well-known/oauth-authorization-server"
            + issuer_path,
            "",
            ""
        )),
        issuer.rstrip("/")
        + "/.well-known/openid-configuration"
    ]

    for url in candidates:
        metadata = get_metadata(url)

        if isinstance(metadata, dict):
            if metadata.get("authorization_endpoint"):
                return metadata

    return None


def main():
    print("DIAGNOSTICO OAUTH - STATSHUB MCP")

    print("\nFASE 1: RECURSO PROTEGIDO")

    resource_metadata = get_metadata(
        RESOURCE_METADATA_URL
    )

    if not resource_metadata:
        print("No se pudieron recuperar los metadatos.")
        return

    authorization_servers = resource_metadata.get(
        "authorization_servers", []
    )

    print("\nSERVIDORES DE AUTORIZACION:")
    print(json.dumps(
        authorization_servers,
        indent=4
    ))

    if not authorization_servers:
        print("No se anunciaron servidores de autorizacion.")
        return

    print("\nFASE 2: SERVIDOR DE AUTORIZACION")

    for issuer in authorization_servers:
        print(f"\nISSUER: {issuer}")

        metadata = discover_authorization_server(issuer)

        if not metadata:
            print("No se encontraron metadatos validos.")
            continue

        print("\n" + "=" * 70)
        print("RESUMEN DE CAPACIDADES OAUTH")
        print("=" * 70)

        fields = [
            "issuer",
            "authorization_endpoint",
            "token_endpoint",
            "registration_endpoint",
            "revocation_endpoint",
            "scopes_supported",
            "response_types_supported",
            "grant_types_supported",
            "code_challenge_methods_supported",
            "token_endpoint_auth_methods_supported",
            "client_id_metadata_document_supported"
        ]

        for field in fields:
            value = metadata.get(
                field,
                "NO ESPECIFICADO"
            )

            print(
                f"{field}: "
                f"{json.dumps(value, ensure_ascii=False)}"
            )

    print("\n" + "=" * 70)
    print("DIAGNOSTICO OAUTH FINALIZADO")
    print("=" * 70)


if __name__ == "__main__":
    main()
