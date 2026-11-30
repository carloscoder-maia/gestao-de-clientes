import os


# Configurações gerais
class Config:
    DEBUG = False
    TESTING = False

    HOST = os.getenv("HOST", "127.0.0.1")
    PORT = int(os.getenv("PORT", "5000"))

    SWAGGER = {
        "title": "GestaoPy API",
        "description": "API REST para gerenciamento de clientes.",
        "version": "1.0.0",
        "uiversion": 3
    }


# Ambiente de desenvolvimento
class DevelopmentConfig(Config):
    DEBUG = True


# Ambiente de produção
class ProductionConfig(Config):
    DEBUG = False
    HOST = "0.0.0.0"


# Ambiente de testes
class TestingConfig(Config):
    DEBUG = False
    TESTING = True


# Ambientes disponíveis
config = {
    "development": DevelopmentConfig,
    "production": ProductionConfig,
    "testing": TestingConfig
}