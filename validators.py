import re


def validar_nome(nome):
    return (
        isinstance(nome, str)
        and len(nome.strip()) >= 3
        and all(
            caractere.isalpha() or caractere in " -'"
            for caractere in nome
        )
    )


def validar_email(email):
    if not isinstance(email, str):
        return False

    padrao = r"^[^\s@]+@[^\s@]+\.[^\s@]+$"

    return bool(re.fullmatch(padrao, email))


def validar_telefone(telefone):
    if not isinstance(telefone, str):
        return False

    padrao = r"[0-9]{10,11}"

    return bool(re.fullmatch(padrao, telefone))


def validar_cliente(dados):
    if not isinstance(dados, dict):
        return "JSON inválido"

    if not validar_nome(dados.get("nome")):
        return "Nome inválido"

    if not validar_email(dados.get("email")):
        return "Email inválido"

    telefone = dados.get("telefone")

    if telefone is not None:
        if not validar_telefone(telefone):
            return "Telefone inválido"

    endereco = dados.get("endereco")

    if endereco is not None:
        if not isinstance(endereco, str):
            return "Endereço inválido"

    return None
