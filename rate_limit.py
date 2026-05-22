import time
from collections import defaultdict

from starlette.middleware.base import BaseHTTPMiddleware
from starlette.requests import Request
from starlette.responses import JSONResponse, Response

LIMITE_REQUISICOES = 60
JANELA_SEGUNDOS = 60


class RateLimitMiddleware(BaseHTTPMiddleware):
    def __init__(self, app):
        super().__init__(app)
        self._requisicoes: dict[str, list[float]] = defaultdict(list)

    def _limpar_expiradas(self, cliente: str, agora: float) -> None:
        self._requisicoes[cliente] = [
            momento
            for momento in self._requisicoes[cliente]
            if agora - momento < JANELA_SEGUNDOS
        ]

    def _cabecalhos_rate_limit(self, restantes: int, reset_em: int) -> dict[str, str]:
        return {
            "X-RateLimit-Limit": str(LIMITE_REQUISICOES),
            "X-RateLimit-Remaining": str(max(restantes, 0)),
            "X-RateLimit-Reset": str(reset_em),
        }

    async def dispatch(self, request: Request, call_next) -> Response:
        cliente = request.client.host if request.client else "desconhecido"
        agora = time.time()

        self._limpar_expiradas(cliente, agora)
        historico = self._requisicoes[cliente]

        if len(historico) >= LIMITE_REQUISICOES:
            reset_em = int(JANELA_SEGUNDOS - (agora - historico[0]))
            return JSONResponse(
                status_code=429,
                content={
                    "detail": "Limite de 60 requisições por minuto excedido. Aguarde e tente novamente.",
                },
                headers=self._cabecalhos_rate_limit(0, reset_em),
            )

        historico.append(agora)
        restantes = LIMITE_REQUISICOES - len(historico)
        reset_em = int(JANELA_SEGUNDOS - (agora - historico[0]))

        resposta = await call_next(request)
        for chave, valor in self._cabecalhos_rate_limit(restantes, reset_em).items():
            resposta.headers[chave] = valor

        return resposta
