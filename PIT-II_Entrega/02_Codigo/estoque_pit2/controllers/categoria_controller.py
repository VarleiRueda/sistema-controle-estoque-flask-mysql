"""Controller: Categorias."""
import pymysql
from flask import Blueprint, flash, redirect, render_template, request, url_for

from controllers.validadores import validar_categoria
from models import categoria as model

bp = Blueprint("categorias", __name__, url_prefix="/categorias")


@bp.route("/")
def listar():
    return render_template("categorias/lista.html", categorias=model.listar())


@bp.route("/nova", methods=["GET", "POST"])
def nova():
    if request.method == "POST":
        dados, erros = validar_categoria(request.form)
        if not erros:
            try:
                model.criar(dados["nome"], dados["descricao"])
                flash("Categoria cadastrada com sucesso.", "sucesso")
                return redirect(url_for("categorias.listar"))
            except pymysql.err.IntegrityError:
                erros.append("Já existe uma categoria com esse nome.")
        for e in erros:
            flash(e, "erro")
        return render_template("categorias/form.html", categoria=dados, titulo="Nova categoria")
    return render_template("categorias/form.html", categoria={}, titulo="Nova categoria")


@bp.route("/<int:categoria_id>/editar", methods=["GET", "POST"])
def editar(categoria_id):
    categoria = model.buscar(categoria_id)
    if categoria is None:
        flash("Categoria não encontrada.", "erro")
        return redirect(url_for("categorias.listar"))
    if request.method == "POST":
        dados, erros = validar_categoria(request.form)
        if not erros:
            try:
                model.atualizar(categoria_id, dados["nome"], dados["descricao"])
                flash("Categoria atualizada.", "sucesso")
                return redirect(url_for("categorias.listar"))
            except pymysql.err.IntegrityError:
                erros.append("Já existe uma categoria com esse nome.")
        for e in erros:
            flash(e, "erro")
        categoria = {**categoria, **dados}
    return render_template("categorias/form.html", categoria=categoria, titulo="Editar categoria")


@bp.route("/<int:categoria_id>/excluir", methods=["POST"])
def excluir(categoria_id):
    try:
        model.excluir(categoria_id)
        flash("Categoria excluída.", "sucesso")
    except pymysql.err.IntegrityError:
        flash("Não é possível excluir: há produtos nesta categoria.", "erro")
    return redirect(url_for("categorias.listar"))
