import csv
import sqlite3
from pathlib import Path

DIRETORIO_BASE = Path(__file__).parent
CAMINHO_BANCO = DIRETORIO_BASE / "banco_dados.db"
CAMINHO_CSV = DIRETORIO_BASE / "produtos_api.csv"


def obter_conexao() -> sqlite3.Connection:
    conexao = sqlite3.connect(CAMINHO_BANCO)
    conexao.row_factory = sqlite3.Row
    return conexao


def criar_tabela() -> None:
    with obter_conexao() as conexao:
        conexao.execute(
            """
            CREATE TABLE IF NOT EXISTS Produtos (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                produto TEXT NOT NULL,
                categoria TEXT NOT NULL,
                valor REAL NOT NULL
            )
            """
        )
        conexao.commit()


def tabela_esta_vazia() -> bool:
    with obter_conexao() as conexao:
        quantidade = conexao.execute("SELECT COUNT(*) FROM Produtos").fetchone()[0]
        return quantidade == 0


def popular_banco() -> None:
    if not tabela_esta_vazia():
        return

    with open(CAMINHO_CSV, newline="", encoding="utf-8") as arquivo:
        leitor = csv.DictReader(arquivo)
        registros = [
            (linha["produto"], linha["categoria"], float(linha["valor"]))
            for linha in leitor
        ]

    with obter_conexao() as conexao:
        conexao.executemany(
            "INSERT INTO Produtos (produto, categoria, valor) VALUES (?, ?, ?)",
            registros,
        )
        conexao.commit()


def inicializar_banco() -> None:
    criar_tabela()
    popular_banco()


def _linha_para_dict(linha: sqlite3.Row) -> dict:
    return {
        "id": linha["id"],
        "produto": linha["produto"],
        "categoria": linha["categoria"],
        "valor": linha["valor"],
    }


def _montar_filtros(
    id_produto: int | None,
    produto: str | None,
    categoria: str | None,
) -> tuple[str, list]:
    condicoes = []
    parametros: list = []

    if id_produto is not None:
        condicoes.append("id = ?")
        parametros.append(id_produto)

    if produto is not None:
        condicoes.append("produto LIKE ?")
        parametros.append(f"%{produto}%")

    if categoria is not None:
        condicoes.append("categoria LIKE ?")
        parametros.append(f"%{categoria}%")

    clausula_where = f"WHERE {' AND '.join(condicoes)}" if condicoes else ""
    return clausula_where, parametros


def contar_produtos(
    id_produto: int | None = None,
    produto: str | None = None,
    categoria: str | None = None,
) -> int:
    clausula_where, parametros = _montar_filtros(id_produto, produto, categoria)

    with obter_conexao() as conexao:
        total = conexao.execute(
            f"SELECT COUNT(*) FROM Produtos {clausula_where}",
            parametros,
        ).fetchone()[0]

    return total


def listar_produtos(
    page: int = 1,
    limit: int = 10,
    id_produto: int | None = None,
    produto: str | None = None,
    categoria: str | None = None,
) -> list[dict]:
    clausula_where, parametros = _montar_filtros(id_produto, produto, categoria)
    offset = (page - 1) * limit

    with obter_conexao() as conexao:
        linhas = conexao.execute(
            f"""
            SELECT id, produto, categoria, valor
            FROM Produtos
            {clausula_where}
            ORDER BY id
            LIMIT ? OFFSET ?
            """,
            [*parametros, limit, offset],
        ).fetchall()

    return [_linha_para_dict(linha) for linha in linhas]


def criar_produto(produto: str, categoria: str, valor: float) -> dict:
    with obter_conexao() as conexao:
        cursor = conexao.execute(
            "INSERT INTO Produtos (produto, categoria, valor) VALUES (?, ?, ?)",
            (produto, categoria, valor),
        )
        conexao.commit()
        id_produto = cursor.lastrowid

    return obter_produto_por_id(id_produto)


def obter_produto_por_id(id_produto: int) -> dict | None:
    with obter_conexao() as conexao:
        linha = conexao.execute(
            "SELECT id, produto, categoria, valor FROM Produtos WHERE id = ?",
            (id_produto,),
        ).fetchone()

    if linha is None:
        return None

    return _linha_para_dict(linha)


def substituir_produto(
    id_produto: int,
    produto: str,
    categoria: str,
    valor: float,
) -> dict | None:
    if obter_produto_por_id(id_produto) is None:
        return None

    with obter_conexao() as conexao:
        conexao.execute(
            """
            UPDATE Produtos
            SET produto = ?, categoria = ?, valor = ?
            WHERE id = ?
            """,
            (produto, categoria, valor, id_produto),
        )
        conexao.commit()

    return obter_produto_por_id(id_produto)


def atualizar_produto_parcial(
    id_produto: int,
    produto: str | None = None,
    categoria: str | None = None,
    valor: float | None = None,
) -> dict | None:
    if obter_produto_por_id(id_produto) is None:
        return None

    campos: list[str] = []
    parametros: list = []

    if produto is not None:
        campos.append("produto = ?")
        parametros.append(produto)

    if categoria is not None:
        campos.append("categoria = ?")
        parametros.append(categoria)

    if valor is not None:
        campos.append("valor = ?")
        parametros.append(valor)

    with obter_conexao() as conexao:
        conexao.execute(
            f"UPDATE Produtos SET {', '.join(campos)} WHERE id = ?",
            [*parametros, id_produto],
        )
        conexao.commit()

    return obter_produto_por_id(id_produto)


def excluir_produto(id_produto: int) -> dict | None:
    produto = obter_produto_por_id(id_produto)

    if produto is None:
        return None

    with obter_conexao() as conexao:
        conexao.execute("DELETE FROM Produtos WHERE id = ?", (id_produto,))
        conexao.commit()

    return produto
