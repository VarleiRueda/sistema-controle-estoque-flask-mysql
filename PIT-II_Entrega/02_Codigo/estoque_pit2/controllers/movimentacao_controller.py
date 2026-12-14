"""Controller: Movimentações de estoque."""
from flask import Blueprint, flash, redirect, render_template, request, url_for

from controllers.validadores import validar_movimentacao
from models import movimentacao as model
from models import produto as produto_model

bp = Blueprint("movimentacoes", __name__, url_prefix="/movimentacoes")


@bp.route("/")
def listar():
    return render_template("movimentacoes/lista.html", movimentacoes=model.listar())


@bp.route("/nova", methods=["GET", "POST"])
def nova():
    produtos = produto_model.listar()
    if request.method == "POST":
        dados, erros = validar_movimentacao(request.form)
        if not erros:
            try:
                novo_saldo = model.registrar(
                    dados["produto_id"], dados["tipo"],
                    dados["quantidade"], dados["observacao"],
                )
                flash(f"Movimentação registrada. Novo saldo: {novo_saldo}.", "sucesso")
                return redirect(url_for("movimentacoes.listar"))
            except model.EstoqueInsuficiente as e:
                erros.append(str(e))
            except LookupError as e:
                erros.append(str(e))
        for e in erros:
            flash(e, "erro")
        return render_template("movimentacoes/form.html", produtos=produtos, mov=request.form)
    return render_template(
        "movimentacoes/form.html", produtos=produtos,
        mov={"produto_id": request.args.get("produto_id", "")},
    )
