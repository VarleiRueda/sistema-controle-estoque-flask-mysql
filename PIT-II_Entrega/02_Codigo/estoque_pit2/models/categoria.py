"""Model: Categoria."""
from models.db import cursor


def listar():
    with cursor() as cur:
        cur.execute(
            """SELECT c.*, COUNT(p.id) AS total_produtos
               FROM categorias c
               LEFT JOIN produtos p ON p.categoria_id = c.id
               GROUP BY c.id ORDER BY c.nome"""
        )
        return cur.fetchall()


def buscar(categoria_id):
    with cursor() as cur:
        cur.execute("SELECT * FROM categorias WHERE id = %s", (categoria_id,))
        return cur.fetchone()


def criar(nome, descricao):
    with cursor() as cur:
        cur.execute(
            "INSERT INTO categorias (nome, descricao) VALUES (%s, %s)",
            (nome, descricao or None),
        )
        return cur.lastrowid


def atualizar(categoria_id, nome, descricao):
    with cursor() as cur:
        cur.execute(
            "UPDATE categorias SET nome = %s, descricao = %s WHERE id = %s",
            (nome, descricao or None, categoria_id),
        )


def excluir(categoria_id):
    with cursor() as cur:
        cur.execute("DELETE FROM categorias WHERE id = %s", (categoria_id,))
