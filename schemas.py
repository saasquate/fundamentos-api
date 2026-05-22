from pydantic import BaseModel, Field


class Produto(BaseModel):
    id: int
    produto: str
    categoria: str
    valor: float


class ProdutoCriar(BaseModel):
    produto: str = Field(..., min_length=1)
    categoria: str = Field(..., min_length=1)
    valor: float = Field(..., gt=0)


class ProdutoAtualizar(BaseModel):
    produto: str | None = Field(None, min_length=1)
    categoria: str | None = Field(None, min_length=1)
    valor: float | None = Field(None, gt=0)
