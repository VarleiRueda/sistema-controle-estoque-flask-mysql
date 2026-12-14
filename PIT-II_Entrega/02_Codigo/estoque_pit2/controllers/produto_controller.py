"""Controller: Produtos."""
import pymysql
from flask import Blueprint, flash, redirect, render_template, request, url_for

from controllers.validadores import validar_produto
from models import categoria as categoria_model
from models import produto as model

bp = Blueprint("produtos", __name__, url_prefix="/produtos")


def _form(produto, titulo, editando=False):
    return render_template(
        "produtos/form.html",
        produto=produto,
        titulo=titulo,
        editando=editando,
        categorias=categoria_model.listar(),
    )


@bp.route("/")
def listar():
    busca = request.args.get("q", "").strip()
    return render_template("produtos/lista.html", produtos=model.listar(busca), busca=busca)


@bp.route("/novo", methods=["GET", "POST"])
def novo():
    if request.method == "POST":
        dados, erros = validar_produto(request.form)
        if not erros:
            try:
                model.criar(dados)
                flash("Produto cadastrado com sucesso.", "sucesso")
                return redirect(url_for("produtos.listar"))
            except pymysql.err.IntegrityError:
                erros.append("Código já cadastrado ou categoria inválida.")
        for e in erros:
            flash(e, "erro")
        return _form(request.form, "Novo produto")
    return _form({}, "Novo produto")


@bp.route("/<int:produto_id>/editar", methods=["GET", "POST"])
def editar(produto_id):
    produto = model.buscar(produto_id)
    if produto is None:
        flash("Produto não encontrado.", "erro")
        return redirect(url_for("produtos.listar"))
    if request.method == "POST":
        dados, erros = validar_produto(request.form, com_quantidade=False)
        if not erros:
            try:
                model.atualizar(produto_id, dados)
                flash("Produto atualizado.", "sucesso")
                return redirect(url_for("produtos.listar"))
            except pymysql.err.IntegrityError:
                erros.append("Código já cadastrado ou categoria inválida.")
        for e in erros:
            flash(e, "erro")
        produto = {**produto, **request.form.to_dict()}
    return _form(produto, "Editar produto", editando=True)


@bp.route("/<int:produto_id>/excluir", methods=["POST"])
def excluir(produto_id):
    model.excluir(produto_id)
    flash("Produto excluído.", "sucesso")
    return redirect(url_for("produtos.listar"))
