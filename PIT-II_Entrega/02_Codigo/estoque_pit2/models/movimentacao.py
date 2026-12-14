"""Model: Movimentação de estoque (entrada/saída)."""
from models.db import cursor


class EstoqueInsuficiente(Exception):
    pass


def listar(limite=100):
    with cursor() as cur:
        cur.execute(
            """SELECT m.*, p.nome AS produto_nome, p.codigo AS produto_codigo
               FROM movimentacoes m JOIN produtos p ON p.id = m.produto_id
               ORDER BY m.criado_em DESC, m.id DESC LIMIT %s""",
            (limite,),
        )
        return cur.fetchall()


def registrar(produto_id, tipo, quantidade, observacao):
    """Registra a movimentação e atualiza o saldo na mesma transação."""
    with cursor() as cur:
        cur.execute(
            "SELECT quantidade FROM produtos WHERE id = %s FOR UPDATE", (produto_id,)
        )
        produto = cur.fetchone()
        if produto is None:
            raise LookupError("Produto não encontrado.")

        saldo = produto["quantidade"]
        if tipo == "SAIDA":
            if quantidade > saldo:
                raise EstoqueInsuficiente(
                    f"Saldo insuficiente: disponível {saldo}, solicitado {quantidade}."
                )
            novo_saldo = saldo - quantidade
        else:
            novo_saldo = saldo + quantidade

        cur.execute(
            """INSERT INTO movimentacoes (produto_id, tipo, quantidade, observacao)
               VALUES (%s, %s, %s, %s)""",
            (produto_id, tipo, quantidade, observacao or None),
        )
        cur.execute(
            "UPDATE produtos SET quantidade = %s WHERE id = %s",
            (novo_saldo, produto_id),
        )
        return novo_saldo
