"""Model: Produto."""
from models.db import cursor

_SELECT = """SELECT p.*, c.nome AS categoria_nome
             FROM produtos p JOIN categorias c ON c.id = p.categoria_id"""


def listar(busca=None):
    sql = _SELECT
    params = ()
    if busca:
        sql += " WHERE p.nome LIKE %s OR p.codigo LIKE %s"
        params = (f"%{busca}%", f"%{busca}%")
    sql += " ORDER BY p.nome"
    with cursor() as cur:
        cur.execute(sql, params)
        return cur.fetchall()


def buscar(produto_id):
    with cursor() as cur:
        cur.execute(_SELECT + " WHERE p.id = %s", (produto_id,))
        return cur.fetchone()


def criar(d):
    with cursor() as cur:
        cur.execute(
            """INSERT INTO produtos
               (codigo, nome, categoria_id, preco, quantidade, estoque_minimo)
               VALUES (%s, %s, %s, %s, %s, %s)""",
            (d["codigo"], d["nome"], d["categoria_id"], d["preco"],
             d["quantidade"], d["estoque_minimo"]),
        )
        produto_id = cur.lastrowid
        if d["quantidade"] > 0:
            cur.execute(
                """INSERT INTO movimentacoes (produto_id, tipo, quantidade, observacao)
                   VALUES (%s, 'ENTRADA', %s, 'Estoque inicial')""",
                (produto_id, d["quantidade"]),
            )
        return produto_id


def atualizar(produto_id, d):
    """Atualiza dados cadastrais. A quantidade só muda via movimentação."""
    with cursor() as cur:
        cur.execute(
            """UPDATE produtos SET codigo=%s, nome=%s, categoria_id=%s,
               preco=%s, estoque_minimo=%s WHERE id=%s""",
            (d["codigo"], d["nome"], d["categoria_id"], d["preco"],
             d["estoque_minimo"], produto_id),
        )


def excluir(produto_id):
    with cursor() as cur:
        cur.execute("DELETE FROM produtos WHERE id = %s", (produto_id,))


def estoque_baixo():
    with cursor() as cur:
        cur.execute(
            _SELECT + " WHERE p.quantidade <= p.estoque_minimo ORDER BY p.quantidade"
        )
        return cur.fetchall()


def resumo():
    with cursor() as cur:
        cur.execute(
            """SELECT COUNT(*) AS total_produtos,
                      COALESCE(SUM(quantidade), 0) AS total_itens,
                      COALESCE(SUM(quantidade * preco), 0) AS valor_total
               FROM produtos"""
        )
        return cur.fetchone()
