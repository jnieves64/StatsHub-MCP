
from mcp.shared.auth import (
    OAuthToken,
    OAuthClientInformationFull
)


class MemoryTokenStorage:

    def __init__(self):
        self._tokens = None
        self._client_info = None

    async def get_tokens(self) -> OAuthToken | None:
        return self._tokens

    async def set_tokens(
        self,
        tokens: OAuthToken
    ) -> None:

        self._tokens = tokens

        print("[OAUTH] Token de acceso recibido.")
        print(
            "[OAUTH] Refresh token disponible:",
            bool(tokens.refresh_token)
        )
        print(
            "[OAUTH] Expiracion en segundos:",
            tokens.expires_in
        )

    async def get_client_info(
        self
    ) -> OAuthClientInformationFull | None:

        return self._client_info

    async def set_client_info(
        self,
        client_info: OAuthClientInformationFull
    ) -> None:

        self._client_info = client_info

        print("[OAUTH] Cliente registrado correctamente.")
