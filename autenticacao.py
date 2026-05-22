from fastapi import HTTPException, Security
from fastapi.security import APIKeyHeader

API_KEY = "j0DZmz6vupEWHEYzMiDy7nrZXMLZ3abJG0ygN4EJ778YMxao"

_cabecalho_api_key = APIKeyHeader(name="X-API-Key", auto_error=False)


async def verificar_api_key(api_key: str | None = Security(_cabecalho_api_key)) -> str:
    if api_key is None or api_key != API_KEY:
        raise HTTPException(
            status_code=401,
            detail="API Key inválida ou não informada",
        )
    return api_key
