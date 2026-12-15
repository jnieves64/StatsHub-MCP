
import importlib
import inspect
import pkgutil
from importlib.metadata import version

import mcp
import mcp.client


def inspect_object(name, obj):
    print(f"\nOBJETO: {name}")

    try:
        print(f"Firma: {inspect.signature(obj)}")
    except (TypeError, ValueError):
        print("Firma: No disponible")

    if inspect.isclass(obj):
        fields = getattr(obj, "model_fields", None)

        if fields:
            print("\nCampos del modelo:")

            for field_name, field in fields.items():
                print(
                    f"  {field_name}: "
                    f"{field.annotation}"
                )

        print("\nMetodos publicos:")

        for method_name, method in inspect.getmembers(
            obj, predicate=inspect.isroutine
        ):
            if method_name.startswith("_"):
                continue

            try:
                signature = inspect.signature(method)
                print(f"  {method_name}{signature}")
            except (TypeError, ValueError):
                print(f"  {method_name}")


def inspect_module(module_name, target_names):
    print("\n" + "=" * 70)
    print(f"MODULO: {module_name}")
    print("=" * 70)

    try:
        module = importlib.import_module(module_name)

        print(f"Ubicacion: {module.__file__}")

        print("\nObjetos publicos disponibles:")

        public_names = [
            name for name in dir(module)
            if not name.startswith("_")
        ]

        print(", ".join(public_names))

        for name in target_names:
            obj = getattr(module, name, None)

            if obj is None:
                print(f"\n{name}: NO DISPONIBLE")
                continue

            inspect_object(name, obj)

    except Exception as error:
        print(f"ERROR: {type(error).__name__}")
        print(f"DETALLE: {error}")


def main():
    print("INSPECCION DEL SDK MCP")
    print(f"Version instalada: {version('mcp')}")
    print(f"Ubicacion: {mcp.__file__}")

    print("\nSUBMODULOS DE MCP.CLIENT:")

    for module in pkgutil.iter_modules(
        mcp.client.__path__
    ):
        print(f"  {module.name}")

    modules = {
        "mcp.client.auth": [
            "OAuthClientProvider",
            "TokenStorage"
        ],
        "mcp.client.streamable_http": [
            "streamablehttp_client",
            "streamable_http_client"
        ],
        "mcp.shared.auth": [
            "OAuthClientMetadata",
            "OAuthClientInformationFull",
            "OAuthToken"
        ],
        "mcp.client.session": [
            "ClientSession"
        ],
        "mcp": [
            "ClientSession"
        ]
    }

    for module_name, target_names in modules.items():
        inspect_module(module_name, target_names)

    print("\n" + "=" * 70)
    print("INSPECCION FINALIZADA")
    print("=" * 70)


if __name__ == "__main__":
    main()
