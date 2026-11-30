from flask import Flask, jsonify
from flasgger import Swagger, swag_from
from database import criar_tabela
from config import config
from routes.clientes import clientes_bp
from services.cliente_service import (
    DadosInvalidosError,
    ClienteNaoEncontradoError
)
import sqlite3
import os


# Configuração da aplicação
app = Flask(__name__)

ambiente = os.getenv("APP_ENV", "development")
app.config.from_object(config[ambiente])

app.json.ensure_ascii = False

swagger = Swagger(app)


# Inicialização do banco de dados
criar_tabela()


# Rotas de cadastro, listagem, busca, atualização e exclusão de clientes
app.register_blueprint(clientes_bp)


# Verificar disponibilidade da API
@app.route("/", methods=["GET"])
@swag_from("docs/home.yml")
def home():
    return jsonify({
        "message": "GestaoPy API",
        "status": "online"
    }), 200


# Tratamento de dados inválidos
@app.errorhandler(DadosInvalidosError)
def tratar_dados_invalidos(erro):
    return jsonify({
        "erro": str(erro)
    }), 400


# Tratamento de cliente não encontrado
@app.errorhandler(ClienteNaoEncontradoError)
def tratar_cliente_nao_encontrado(erro):
    return jsonify({
        "erro": str(erro)
    }), 404


# Tratamento de conflitos no banco de dados
@app.errorhandler(sqlite3.IntegrityError)
def tratar_conflito(erro):
    return jsonify({
        "erro": "Conflito de dados"
    }), 409


# Tratamento de erros internos
@app.errorhandler(sqlite3.Error)
def tratar_erro_banco(erro):
    app.logger.exception("Erro no banco de dados")

    return jsonify({
        "erro": "Erro interno no banco de dados"
    }), 500


# Inicialização do servidor
if __name__ == "__main__":
    app.run(
        host=app.config["HOST"],
        port=app.config["PORT"],
        debug=app.config["DEBUG"]
    )