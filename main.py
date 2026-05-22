from contextlib import asynccontextmanager
from pathlib import Path

from fastapi import FastAPI
from fastapi.responses import HTMLResponse

from database import inicializar_banco
from rate_limit import RateLimitMiddleware
from rotas.produtos import router as router_produtos

DIRETORIO_BASE = Path(__file__).parent
CAMINHO_DOCUMENTACAO = DIRETORIO_BASE / "templates" / "index.html"


@asynccontextmanager
async def lifespan(app: FastAPI):
    inicializar_banco()
    yield


app = FastAPI(
    title="Fundamentos de API",
    description="API de Produtos para o curso Fundamentos de API",
    lifespan=lifespan,
)

app.add_middleware(RateLimitMiddleware)
app.include_router(router_produtos)


@app.get("/", response_class=HTMLResponse, include_in_schema=False)
async def documentacao():
    return HTMLResponse(content=CAMINHO_DOCUMENTACAO.read_text(encoding="utf-8"))
