from validators import (
    validar_nome,
    validar_email,
    validar_telefone,
    validar_cliente
)


def test_nome_valido():
    assert validar_nome("João Silva") is True


def test_nome_invalido():
    assert validar_nome("123456") is False


def test_nome_vazio():
    assert validar_nome("   ") is False


def test_email_valido():
    assert validar_email("joao@example.com") is True


def test_email_invalido():
    assert validar_email("joao123") is False


def test_telefone_valido():
    assert validar_telefone("19988887777") is True


def test_telefone_invalido():
    assert validar_telefone("abcdef") is False


def test_cliente_valido():
    dados = {
        "nome": "João Silva",
        "email": "joao@example.com",
        "telefone": "19988887777",
        "endereco": "Campinas, SP"
    }

    assert validar_cliente(dados) is None


def test_cliente_invalido():
    dados = {
        "nome": "João Silva",
        "email": "email_invalido"
    }

    assert validar_cliente(dados) == "Email inválido"


def test_json_invalido():
    assert validar_cliente(None) == "JSON inválido"
