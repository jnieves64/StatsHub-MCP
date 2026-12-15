
import asyncio
import hmac
import queue
import threading
import webbrowser

from http.server import (
    BaseHTTPRequestHandler,
    HTTPServer
)

from urllib.parse import urlsplit, parse_qs

from mcp.client.auth import AuthorizationCodeResult


class OAuthCallbackServer:

    def __init__(self):
        self._results = queue.Queue(maxsize=1)
        self._expected_state = None
        self._server = None
        self._thread = None

    def __enter__(self):

        parent = self

        class CallbackHandler(BaseHTTPRequestHandler):

            def respond(self, status, message):
                body = message.encode("utf-8")

                self.send_response(status)
                self.send_header(
                    "Content-Type",
                    "text/plain; charset=utf-8"
                )
                self.send_header("Cache-Control", "no-store")
                self.send_header("Content-Length", str(len(body)))
                self.end_headers()
                self.wfile.write(body)

            def do_GET(self):

                parsed = urlsplit(self.path)

                if parsed.path != "/callback":
                    self.respond(404, "Ruta no encontrada.")
                    return

                params = parse_qs(parsed.query)

                state = params.get("state", [None])[0]

                if (
                    not state
                    or not parent._expected_state
                    or not hmac.compare_digest(
                        state,
                        parent._expected_state
                    )
                ):
                    self.respond(400, "Estado OAuth invalido.")
                    return

                error = params.get("error", [None])[0]
                code = params.get("code", [None])[0]
                issuer = params.get("iss", [None])[0]

                if error:
                    result = RuntimeError(
                        "Autorizacion rechazada por el servidor."
                    )
                    status = 400
                    message = "Autorizacion no completada."

                elif not code:
                    self.respond(400, "Codigo no recibido.")
                    return

                else:
                    result = AuthorizationCodeResult(
                        code=code,
                        state=state,
                        iss=issuer
                    )
                    status = 200
                    message = (
                        "Respuesta de autorizacion recibida. "
                        "Puedes cerrar esta ventana y regresar "
                        "a Visual Studio Code."
                    )

                try:
                    parent._results.put_nowait(result)
                except queue.Full:
                    self.respond(409, "Respuesta ya recibida.")
                    return

                self.respond(status, message)

            def log_message(self, format, *args):
                # Evitar imprimir codigos OAuth en la terminal.
                pass

        self._server = HTTPServer(
            ("127.0.0.1", 0),
            CallbackHandler
        )

        self._thread = threading.Thread(
            target=self._server.serve_forever,
            daemon=True
        )

        self._thread.start()

        print("[CALLBACK] Servidor local iniciado.")
        print("[CALLBACK] URL:", self.redirect_uri)

        return self

    @property
    def redirect_uri(self):

        port = self._server.server_address[1]

        return f"http://127.0.0.1:{port}/callback"

    async def redirect_handler(self, authorization_url):

        parsed = urlsplit(authorization_url)

        if (
            parsed.scheme != "https"
            or parsed.netloc != "www.statshub.com"
            or parsed.path != "/oauth/authorize"
        ):
            raise RuntimeError(
                "Endpoint de autorizacion inesperado."
            )

        params = parse_qs(parsed.query)

        self._expected_state = params.get(
            "state", [None]
        )[0]

        if not self._expected_state:
            raise RuntimeError("Estado OAuth no disponible.")

        if params.get("code_challenge_method") != ["S256"]:
            raise RuntimeError("PKCE S256 no disponible.")

        print("[OAUTH] Abriendo navegador.")
        print("[OAUTH] PKCE S256 identificado.")

        opened = await asyncio.to_thread(
            webbrowser.open,
            authorization_url
        )

        if not opened:
            raise RuntimeError(
                "No fue posible abrir el navegador."
            )

    async def callback_handler(self):

        print("[CALLBACK] Esperando autorizacion...")

        try:
            result = await asyncio.to_thread(
                self._results.get,
                True,
                180
            )
        except queue.Empty:
            raise TimeoutError(
                "Tiempo de autorizacion agotado."
            ) from None

        if isinstance(result, Exception):
            raise result

        print("[CALLBACK] Estado OAuth validado.")
        print("[CALLBACK] Codigo de autorizacion recibido.")

        return result

    def __exit__(self, exc_type, exc_value, traceback):

        if self._server:
            self._server.shutdown()
            self._server.server_close()

        if self._thread:
            self._thread.join(timeout=5)

        print("[CALLBACK] Servidor local cerrado.")
