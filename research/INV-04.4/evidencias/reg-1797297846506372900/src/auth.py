
from mcp.client.auth import OAuthClientProvider
from mcp.shared.auth import OAuthClientMetadata

from .storage import MemoryTokenStorage


MCP_URL = "https://www.statshub.com/mcp"


def create_auth_provider(callback_server):

    storage = MemoryTokenStorage()

    metadata = OAuthClientMetadata(
        client_name="StatsHub Python Diagnostic",
        software_version="0.1.0",
        application_type="native",
        redirect_uris=[
            callback_server.redirect_uri
        ],
        grant_types=[
            "authorization_code",
            "refresh_token"
        ],
        response_types=["code"],
        token_endpoint_auth_method="none",
        scope="statshub:read"
    )

    provider = OAuthClientProvider(
        server_url=MCP_URL,
        client_metadata=metadata,
        storage=storage,
        redirect_handler=(
            callback_server.redirect_handler
        ),
        callback_handler=(
            callback_server.callback_handler
        )
    )

    return provider, storage
