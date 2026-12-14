"""Testes automatizados (pytest).

Os testes de rotas usam "dublês" dos models, então não precisam de MySQL.
"""
from datetime import datetime
from decimal import Decimal

import pytest

from app import create_app
from controllers.validadores import (
    validar_categoria,
    validar_movimentacao,
    validar_produto,
)
from models import categoria as categoria_model
from models import movimentacao as mov_model
from models import produto as produto_model


# ---------------------------------------------------------------- validadores
def test_categoria_valida():
    dados, erros = validar_categoria({"nome": "  Redes ", "descricao": ""})
    assert erros == [] and dados["nome"] == "Redes"


def test_categoria_sem_nome():
    _, erros = validar_categoria({"nome": "   "})
    assert "O nome é obrigatório." in erros


def test_produto_valido_aceita_virgula_no_preco():
    form = {"codigo": "per-001", "nome": "Mouse", "categoria_id": "1",
            "preco": "39,90", "quantidade": "10", "estoque_minimo": "5"}
    dados, erros = validar_produto(form)
    assert erros == []
    assert dados["codigo"] == "PER-001"
    assert dados["preco"] == Decimal("39.90")


@pytest.mark.parametrize("campo,valor", [
    ("preco", "abc"), ("preco", "-1"), ("quantidade", "-3"),
    ("categoria_id", ""), ("codigo", ""), ("nome", ""),
])
def test_produto_invalido(campo, valor):
    form = {"codigo": "X1", "nome": "Item", "categoria_id": "1",
            "preco": "10", "quantidade": "1", "estoque_minimo": "1"}
    form[campo] = valor
    _, erros = validar_produto(form)
    assert erros


def test_movimentacao_valida():
    _, erros = validar_movimentacao(
        {"produto_id": "1", "tipo": "saida", "quantidade": "2"})
    assert erros == []


@pytest.mark.parametrize("form", [
    {"produto_id": "1", "tipo": "OUTRO", "quantidade": "2"},
    {"produto_id": "1", "tipo": "ENTRADA", "quantidade": "0"},
    {"produto_id": "", "tipo": "ENTRADA", "quantidade": "2"},
])
def test_movimentacao_invalida(form):
    _, erros = validar_movimentacao(form)
    assert erros


# --------------------------------------------------------------------- rotas
@pytest.fixture
def client(monkeypatch):
    produto = {
        "id": 1, "codigo": "PER-001", "nome": "Mouse", "categoria_id": 1,
        "categoria_nome": "Periféricos", "preco": Decimal("39.90"),
        "quantidade": 3, "estoque_minimo": 5,
    }
    monkeypatch.setattr(produto_model, "resumo", lambda: {
        "total_produtos": 1, "total_itens": 3, "valor_total": Decimal("119.70")})
    monkeypatch.setattr(produto_model, "estoque_baixo", lambda: [produto])
    monkeypatch.setattr(produto_model, "listar", lambda busca=None: [produto])
    monkeypatch.setattr(produto_model, "buscar", lambda pid: produto if pid == 1 else None)
    monkeypatch.setattr(categoria_model, "listar", lambda: [
        {"id": 1, "nome": "Periféricos", "descricao": None, "total_produtos": 1}])
    monkeypatch.setattr(mov_model, "listar", lambda limite=100: [{
        "criado_em": datetime(2026, 11, 6, 10, 0), "produto_codigo": "PER-001",
        "produto_nome": "Mouse", "tipo": "ENTRADA", "quantidade": 5, "observacao": None}])
    app = create_app()
    app.config["TESTING"] = True
    return app.test_client()


@pytest.mark.parametrize("url", [
    "/", "/produtos/", "/produtos/novo", "/produtos/1/editar",
    "/categorias/", "/categorias/nova", "/movimentacoes/", "/movimentacoes/nova",
])
def test_paginas_respondem_200(client, url):
    assert client.get(url).status_code == 200


def test_painel_mostra_alerta_de_estoque_baixo(client):
    html = client.get("/").get_data(as_text=True)
    assert "Produtos com estoque baixo" in html and "PER-001" in html


def test_pagina_inexistente_retorna_404(client):
    assert client.get("/nao-existe").status_code == 404


def test_saida_com_saldo_insuficiente_mostra_erro(client, monkeypatch):
    def falha(*args, **kwargs):
        raise mov_model.EstoqueInsuficiente("Saldo insuficiente: disponível 3, solicitado 9.")
    monkeypatch.setattr(mov_model, "registrar", falha)
    resp = client.post("/movimentacoes/nova",
                       data={"produto_id": "1", "tipo": "SAIDA", "quantidade": "9"})
    assert resp.status_code == 200
    assert "Saldo insuficiente" in resp.get_data(as_text=True)


def test_movimentacao_ok_redireciona(client, monkeypatch):
    monkeypatch.setattr(mov_model, "registrar", lambda *a, **k: 8)
    resp = client.post("/movimentacoes/nova",
                       data={"produto_id": "1", "tipo": "ENTRADA", "quantidade": "5"})
    assert resp.status_code == 302
