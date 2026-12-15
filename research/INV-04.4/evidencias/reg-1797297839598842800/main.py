
import asyncio

from src.client import run_client


def report_error(error, level=0):

    prefix = "  " * level

    print(
        f"{prefix}Tipo de error: "
        f"{type(error).__name__}"
    )

    if isinstance(error, BaseExceptionGroup):

        for index, suberror in enumerate(
            error.exceptions, 1
        ):
            print(f"{prefix}Suberror {index}:")
            report_error(suberror, level + 1)

    else:

        if isinstance(error, AttributeError):
            print(
                f"{prefix}Atributo no encontrado:",
                error.name
            )

        traceback = error.__traceback__

        while traceback is not None:

            frame = traceback.tb_frame

            print(
                f"{prefix}Archivo:",
                frame.f_code.co_filename
            )

            print(
                f"{prefix}Linea:",
                traceback.tb_lineno
            )

            print(
                f"{prefix}Funcion:",
                frame.f_code.co_name
            )

            traceback = traceback.tb_next


async def main():

    print("=" * 65)
    print("STATSHUB MCP - CLIENTE PYTHON")
    print("Version: 0.1.1")
    print("Prueba de autenticacion y conexion")
    print("=" * 65)

    await run_client()

    print("\n" + "=" * 65)
    print("PRUEBA FINALIZADA CORRECTAMENTE")
    print("=" * 65)


if __name__ == "__main__":

    try:
        asyncio.run(main())

    except KeyboardInterrupt:
        print("\nProceso cancelado por el usuario.")

    except Exception as error:

        print("\nPRUEBA INTERRUMPIDA")

        report_error(error)

        raise SystemExit(1) from None
