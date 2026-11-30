from flask import Blueprint, jsonify, request, current_app
from flasgger import swag_from
from pathlib import Path
from services import cliente_service
from services.cliente_service import (
    DadosInvalidosError,
    ClienteNaoEncontradoError
)
import sqlite3


clientes_bp = Blueprint("clientes", __name__)

DOCS = Path(__file__).resolve().parent.parent / "docs"


# Tratamento de dados inválidos
@clientes_bp.errorhandler(DadosInvalidosError)
def tratar_dados_invalidos(erro):
    return jsonify({"erro": str(erro)}), 400


# Tratamento de cliente não encontrado
@clientes_bp.errorhandler(ClienteNaoEncontradoError)
def tratar_cliente_nao_encontrado(erro):
    return jsonify({"erro": str(erro)}), 404


# Tratamento de erros no banco de dados
@clientes_bp.errorhandler(sqlite3.Error)
def tratar_erro_banco(erro):
    current_app.logger.exception("Erro no banco de dados")

    return jsonify({
        "erro": "Erro interno no banco de dados"
    }), 500


# Cadastrar cliente
@clientes_bp.route("/clientes", methods=["POST"])
@swag_from(str(DOCS / "cadastrar_cliente.yml"))
def cadastrar_cliente():
    dados = request.get_json(silent=True)

    try:
        id = cliente_service.cadastrar_cliente(dados)

        return jsonify({
            "mensagem": "Cliente cadastrado com sucesso!",
            "id": id
        }), 201

    except sqlite3.IntegrityError:
        return jsonify({
            "erro": "Conflito de dados no cadastro"
        }), 409


# Listar clientes
@clientes_bp.route("/clientes", methods=["GET"])
@swag_from(str(DOCS / "listar_clientes.yml"))
def listar_clientes():
    clientes = cliente_service.listar_clientes()

    return jsonify(clientes), 200


# Buscar cliente pelo ID
@clientes_bp.route("/clientes/<int:id>", methods=["GET"])
@swag_from(str(DOCS / "buscar_cliente.yml"))
def buscar_cliente(id):
    cliente = cliente_service.buscar_cliente(id)

    return jsonify(cliente), 200


# Atualizar cliente
@clientes_bp.route("/clientes/<int:id>", methods=["PUT"])
@swag_from(str(DOCS / "atualizar_cliente.yml"))
def atualizar_cliente(id):
    dados = request.get_json(silent=True)

    try:
        cliente_service.atualizar_cliente(id, dados)

        return jsonify({
            "mensagem": "Cliente atualizado com sucesso!",
            "id": id
        }), 200

    except sqlite3.IntegrityError:
        return jsonify({
            "erro": "Conflito de dados na atualização"
        }), 409


# Excluir cliente
@clientes_bp.route("/clientes/<int:id>", methods=["DELETE"])
@swag_from(str(DOCS / "excluir_cliente.yml"))
def excluir_cliente(id):
    cliente_service.excluir_cliente(id)

    return jsonify({
        "mensagem": "Cliente excluído com sucesso!",
        "id": id
    }), 200