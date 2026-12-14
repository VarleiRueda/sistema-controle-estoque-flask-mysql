"""Validação de entrada (usada pelos controllers e testada isoladamente)."""
from decimal import Decimal, InvalidOperation


def _texto(valor):
    return (valor or "").strip()


def _inteiro(valor, campo, minimo, erros):
    try:
        n = int(_texto(valor))
    except ValueError:
        erros.append(f"{campo} deve ser um número inteiro.")
        return None
    if n < minimo:
        erros.append(f"{campo} deve ser maior ou igual a {minimo}.")
        return None
    return n


def validar_categoria(form):
    erros = []
    nome = _texto(form.get("nome"))
    descricao = _texto(form.get("descricao"))
    if not nome:
        erros.append("O nome é obrigatório.")
    elif len(nome) > 80:
        erros.append("O nome deve ter no máximo 80 caracteres.")
    if len(descricao) > 255:
        erros.append("A descrição deve ter no máximo 255 caracteres.")
    return {"nome": nome, "descricao": descricao}, erros


def validar_produto(form, com_quantidade=True):
    erros = []
    codigo = _texto(form.get("codigo")).upper()
    nome = _texto(form.get("nome"))

    if not codigo:
        erros.append("O código é obrigatório.")
    elif len(codigo) > 30:
        erros.append("O código deve ter no máximo 30 caracteres.")
    if not nome:
        erros.append("O nome é obrigatório.")
    elif len(nome) > 120:
        erros.append("O nome deve ter no máximo 120 caracteres.")

    categoria_id = _inteiro(form.get("categoria_id"), "Categoria", 1, erros)

    preco = None
    try:
        preco = Decimal(_texto(form.get("preco")).replace(",", "."))
        if preco < 0:
            erros.append("O preço não pode ser negativo.")
        preco = preco.quantize(Decimal("0.01"))
    except (InvalidOperation, ValueError):
        erros.append("Preço inválido.")

    quantidade = 0
    if com_quantidade:
        quantidade = _inteiro(form.get("quantidade", "0"), "Quantidade", 0, erros)
    estoque_minimo = _inteiro(form.get("estoque_minimo", "0"), "Estoque mínimo", 0, erros)

    dados = {
        "codigo": codigo, "nome": nome, "categoria_id": categoria_id,
        "preco": preco, "quantidade": quantidade, "estoque_minimo": estoque_minimo,
    }
    return dados, erros


def validar_movimentacao(form):
    erros = []
    produto_id = _inteiro(form.get("produto_id"), "Produto", 1, erros)
    tipo = _texto(form.get("tipo")).upper()
    if tipo not in ("ENTRADA", "SAIDA"):
        erros.append("Tipo de movimentação inválido.")
    quantidade = _inteiro(form.get("quantidade"), "Quantidade", 1, erros)
    observacao = _texto(form.get("observacao"))
    if len(observacao) > 255:
        erros.append("A observação deve ter no máximo 255 caracteres.")
    return {
        "produto_id": produto_id, "tipo": tipo,
        "quantidade": quantidade, "observacao": observacao,
    }, erros
