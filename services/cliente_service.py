from repositories import cliente_repository
from validators import validar_cliente


class DadosInvalidosError(Exception):
    pass


class ClienteNaoEncontradoError(Exception):
    pass


def cadastrar_cliente(dados):
    erro = validar_cliente(dados)

    if erro:
        raise DadosInvalidosError(erro)

    nome = dados.get("nome").strip()
    email = dados.get("email").lower()
    telefone = dados.get("telefone")
    endereco = dados.get("endereco")

    return cliente_repository.cadastrar_cliente(
        nome, email, telefone, endereco
    )


def listar_clientes():
    return cliente_repository.listar_clientes()


def buscar_cliente(id):
    cliente = cliente_repository.buscar_cliente(id)

    if cliente is None:
        raise ClienteNaoEncontradoError(
            "Cliente não encontrado"
        )

    return cliente


def atualizar_cliente(id, dados):
    erro = validar_cliente(dados)

    if erro:
        raise DadosInvalidosError(erro)

    nome = dados.get("nome").strip()
    email = dados.get("email").lower()
    telefone = dados.get("telefone")
    endereco = dados.get("endereco")

    atualizado = cliente_repository.atualizar_cliente(
        id, nome, email, telefone, endereco
    )

    if not atualizado:
        raise ClienteNaoEncontradoError(
            "Cliente não encontrado"
        )

    return id


def excluir_cliente(id):
    excluido = cliente_repository.excluir_cliente(id)

    if not excluido:
        raise ClienteNaoEncontradoError(
            "Cliente não encontrado"
        )

    return id