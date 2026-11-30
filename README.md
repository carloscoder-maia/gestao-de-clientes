
# GestaoPy API

![Python](https://img.shields.io/badge/Python-3776AB?style=flat-square&logo=python&logoColor=white)
![Flask](https://img.shields.io/badge/Flask-000000?style=flat-square&logo=flask&logoColor=white)
![SQLite](https://img.shields.io/badge/SQLite-003B57?style=flat-square&logo=sqlite&logoColor=white)
![Swagger](https://img.shields.io/badge/Swagger-85EA2D?style=flat-square&logo=swagger&logoColor=black)
![Pytest](https://img.shields.io/badge/Pytest-0A9EDC?style=flat-square&logo=pytest&logoColor=white)

## Sobre o projeto

O GestaoPy é uma API REST para gerenciamento de clientes, desenvolvida em Python utilizando Flask e SQLite.

Desenvolvi este projeto para aprimorar meus conhecimentos em desenvolvimento back-end, integração com bancos de dados e organização de aplicações, aplicando boas práticas de programação e testes automatizados.

## Demonstração online

- [Acessar API](https://gestao-de-clientes-yr82.onrender.com)
- [Documentação Swagger](https://gestao-de-clientes-yr82.onrender.com/apidocs/)

A aplicação está hospedada no Render e pode ser testada diretamente pelo Swagger, sem necessidade de instalação local.

Por utilizar uma hospedagem gratuita, a primeira requisição pode demorar alguns segundos.

A API é destinada à demonstração, não possui autenticação e deve ser utilizada apenas com dados fictícios. Os dados armazenados podem ser perdidos após reinicializações.

## Funcionalidades

- Cadastro, consulta, atualização e exclusão de clientes (CRUD).
- Validação de dados e tratamento de erros.
- Armazenamento de dados com SQLite.
- Documentação interativa com Swagger.
- Testes automatizados com Pytest.

## Tecnologias

- Python
- Flask
- SQLite e SQL
- Swagger / Flasgger
- Pytest
- Postman
- Git

## Estrutura do projeto

O projeto foi organizado em camadas para separar as rotas, regras de negócio e operações com o banco de dados.

```text
gestaopy/
├── docs/
├── repositories/
├── routes/
├── services/
├── tests/
├── app.py
├── config.py
├── database.py
├── validators.py
├── requirements.txt
├── .gitignore
└── README.md
```

## Endpoints

| Método | Rota | Descrição |
|--------|------|-----------|
| GET | / | Status da API |
| POST | /clientes | Cadastrar cliente |
| GET | /clientes | Listar clientes |
| GET | /clientes/{id} | Buscar cliente |
| PUT | /clientes/{id} | Atualizar cliente |
| DELETE | /clientes/{id} | Excluir cliente |

## Como executar

Crie e ative o ambiente virtual no Windows:

```powershell
python -m venv venv
.\venv\Scripts\Activate.ps1
```

Instale as dependências:

```bash
pip install -r requirements.txt
```

Inicie a aplicação:

```bash
python app.py
```

API: http://127.0.0.1:5000

Swagger: http://127.0.0.1:5000/apidocs/

## Testes

O projeto conta com 19 testes automatizados aprovados, incluindo validações de dados e operações da API.

```bash
python -m pytest -v
```

## Próximas melhorias

- Autenticação com JWT.
- Integração com PostgreSQL.
- Utilização do Docker.
- Paginação e filtros de pesquisa.
