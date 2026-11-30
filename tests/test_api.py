import pytest
import database


@pytest.fixture
def client(tmp_path, monkeypatch):
    banco_teste = tmp_path / "clientes_teste.db"

    monkeypatch.setattr(database, "DATABASE", banco_teste)

    from app import app

    database.criar_tabela()

    app.config["TESTING"] = True

    with app.test_client() as client:
        yield client


@pytest.fixture
def cliente_exemplo():
    return {
        "nome": "João Silva",
        "email": "joao@example.com",
        "telefone": "19988887777",
        "endereco": "Campinas, SP"
    }


# Testar disponibilidade da API
def test_home(client):
    resposta = client.get("/")

    assert resposta.status_code == 200
    assert resposta.get_json()["status"] == "online"


# Testar cadastro de cliente
def test_cadastrar_cliente(client, cliente_exemplo):
    resposta = client.post("/clientes", json=cliente_exemplo)

    assert resposta.status_code == 201
    assert "id" in resposta.get_json()


# Testar listagem de clientes
def test_listar_clientes(client, cliente_exemplo):
    client.post("/clientes", json=cliente_exemplo)

    resposta = client.get("/clientes")

    assert resposta.status_code == 200
    assert len(resposta.get_json()) == 1


# Testar busca de cliente
def test_buscar_cliente(client, cliente_exemplo):
    cadastro = client.post("/clientes", json=cliente_exemplo)
    id_cliente = cadastro.get_json()["id"]

    resposta = client.get(f"/clientes/{id_cliente}")

    assert resposta.status_code == 200
    assert resposta.get_json()["nome"] == "João Silva"


# Testar atualização de cliente
def test_atualizar_cliente(client, cliente_exemplo):
    cadastro = client.post("/clientes", json=cliente_exemplo)
    id_cliente = cadastro.get_json()["id"]

    cliente_exemplo["endereco"] = "Valinhos, SP"

    resposta = client.put(
        f"/clientes/{id_cliente}",
        json=cliente_exemplo
    )

    assert resposta.status_code == 200

    consulta = client.get(f"/clientes/{id_cliente}")

    assert consulta.get_json()["endereco"] == "Valinhos, SP"


# Testar exclusão de cliente
def test_excluir_cliente(client, cliente_exemplo):
    cadastro = client.post("/clientes", json=cliente_exemplo)
    id_cliente = cadastro.get_json()["id"]

    resposta = client.delete(f"/clientes/{id_cliente}")

    assert resposta.status_code == 200

    consulta = client.get(f"/clientes/{id_cliente}")

    assert consulta.status_code == 404


# Testar cadastro inválido
def test_cadastro_invalido(client, cliente_exemplo):
    cliente_exemplo["email"] = "email_invalido"

    resposta = client.post("/clientes", json=cliente_exemplo)

    assert resposta.status_code == 400


# Testar email duplicado
def test_email_duplicado(client, cliente_exemplo):
    client.post("/clientes", json=cliente_exemplo)

    resposta = client.post("/clientes", json=cliente_exemplo)

    assert resposta.status_code == 409


# Testar cliente inexistente
def test_cliente_inexistente(client):
    resposta = client.get("/clientes/999")

    assert resposta.status_code == 404
