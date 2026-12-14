"""Ponto de entrada da aplicação (Flask) - Sistema de Controle de Estoque."""
from flask import Flask, render_template

import config
from controllers import categoria_controller, movimentacao_controller, produto_controller
from models import produto as produto_model


def create_app():
    app = Flask(__name__)
    app.config["SECRET_KEY"] = config.SECRET_KEY

    app.register_blueprint(categoria_controller.bp)
    app.register_blueprint(produto_controller.bp)
    app.register_blueprint(movimentacao_controller.bp)

    @app.route("/")
    def index():
        return render_template(
            "index.html",
            resumo=produto_model.resumo(),
            alertas=produto_model.estoque_baixo(),
        )

    @app.template_filter("moeda")
    def moeda(valor):
        valor = float(valor or 0)
        texto = f"{valor:,.2f}".replace(",", "X").replace(".", ",").replace("X", ".")
        return f"R$ {texto}"

    @app.template_filter("datahora")
    def datahora(valor):
        return valor.strftime("%d/%m/%Y %H:%M") if valor else ""

    @app.errorhandler(404)
    def nao_encontrado(_):
        return render_template("404.html"), 404

    @app.errorhandler(500)
    def erro_interno(_):
        return render_template("500.html"), 500

    return app


if __name__ == "__main__":
    create_app().run(debug=True)
