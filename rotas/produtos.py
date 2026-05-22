import math

from fastapi import APIRouter, Depends, HTTPException, Query, Response, status

from autenticacao import verificar_api_key
from database import (
    atualizar_produto_parcial,
    contar_produtos,
    criar_produto,
    excluir_produto,
    listar_produtos,
    obter_produto_por_id,
    substituir_produto,
)
from schemas import Produto, ProdutoAtualizar, ProdutoCriar

router = APIRouter(tags=["Produtos"])

LIMITE_PADRAO = 10
LIMITE_MAXIMO = 10


def _produto_ou_404(id_produto: int) -> dict:
    produto = obter_produto_por_id(id_produto)
    if produto is None:
        raise HTTPException(status_code=404, detail="Produto não encontrado")
    return produto


def _cabecalhos_paginacao(
    total_itens: int,
    page: int,
    limit: int,
) -> dict[str, str]:
    total_paginas = math.ceil(total_itens / limit) if total_itens > 0 else 0

    return {
        "X-Total-Items": str(total_itens),
        "X-Total-Pages": str(total_paginas),
        "X-Page": str(page),
        "X-Limit": str(limit),
    }


@router.get("/produtos", response_model=list[Produto])
async def listar_todos_produtos(
    response: Response,
    page: int = Query(1, ge=1, description="Número da página"),
    limit: int = Query(
        LIMITE_PADRAO,
        ge=1,
        le=LIMITE_MAXIMO,
        description="Quantidade de itens por página (máximo 10)",
    ),
    id: int | None = Query(None, description="Filtrar por identificador"),
    produto: str | None = Query(None, description="Filtrar por nome do produto"),
    categoria: str | None = Query(None, description="Filtrar por categoria"),
):
    total_itens = contar_produtos(id_produto=id, produto=produto, categoria=categoria)
    produtos = listar_produtos(
        page=page,
        limit=limit,
        id_produto=id,
        produto=produto,
        categoria=categoria,
    )

    for chave, valor in _cabecalhos_paginacao(total_itens, page, limit).items():
        response.headers[chave] = valor

    return produtos


@router.post(
    "/produtos",
    response_model=Produto,
    status_code=status.HTTP_201_CREATED,
)
async def cadastrar_produto(
    dados: ProdutoCriar,
    _: str = Depends(verificar_api_key),
):
    return criar_produto(
        produto=dados.produto,
        categoria=dados.categoria,
        valor=dados.valor,
    )


@router.get("/produtos/{id_produto}", response_model=Produto)
async def consultar_produto_por_id(id_produto: int):
    return _produto_ou_404(id_produto)


@router.put("/produtos/{id_produto}", response_model=Produto)
async def atualizar_produto_completo(
    id_produto: int,
    dados: ProdutoCriar,
    _: str = Depends(verificar_api_key),
):
    produto = substituir_produto(
        id_produto=id_produto,
        produto=dados.produto,
        categoria=dados.categoria,
        valor=dados.valor,
    )

    if produto is None:
        raise HTTPException(status_code=404, detail="Produto não encontrado")

    return produto


@router.patch("/produtos/{id_produto}", response_model=Produto)
async def atualizar_produto_parcialmente(
    id_produto: int,
    dados: ProdutoAtualizar,
    _: str = Depends(verificar_api_key),
):
    campos = dados.model_dump(exclude_unset=True)

    if not campos:
        raise HTTPException(
            status_code=400,
            detail="Informe ao menos um campo para atualizar",
        )

    produto = atualizar_produto_parcial(id_produto=id_produto, **campos)

    if produto is None:
        raise HTTPException(status_code=404, detail="Produto não encontrado")

    return produto


@router.delete("/produtos/{id_produto}", response_model=Produto)
async def excluir_produto_por_id(
    id_produto: int,
    _: str = Depends(verificar_api_key),
):
    produto = excluir_produto(id_produto)

    if produto is None:
        raise HTTPException(status_code=404, detail="Produto não encontrado")

    return produto
