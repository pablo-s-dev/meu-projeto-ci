from app.main import conectar_api, somar


def test_somar_correto():
    assert somar(2, 3) == 5


def test_conectar_api_com_sucesso():
    assert conectar_api() == "Conexão Estabelecida com Sucesso!"
