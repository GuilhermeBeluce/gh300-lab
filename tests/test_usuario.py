import sqlite3
from collections.abc import Iterator
from types import SimpleNamespace
from unittest.mock import MagicMock, patch

import pytest

from usuario import app, buscar_usuario

SQL_BUSCA = "SELECT * FROM usuarios WHERE nome = ?"


@pytest.fixture
def banco() -> Iterator[SimpleNamespace]:
    """Substitui `sqlite3.connect` por mocks.

    Yields:
        Namespace com `connect`, `connection` e `cursor` (mocks).
    """
    with patch("sqlite3.connect") as connect:
        connection = MagicMock()
        cursor = MagicMock()
        connect.return_value = connection
        connection.cursor.return_value = cursor
        yield SimpleNamespace(connect=connect, connection=connection, cursor=cursor)


def test_buscar_usuario_retorna_registro_quando_nome_existe(banco) -> None:
    """Retorna a linha encontrada quando o nome existe."""
    banco.cursor.fetchone.return_value = (1, "Maria")

    assert buscar_usuario("Maria") == (1, "Maria")


def test_buscar_usuario_retorna_none_quando_nome_nao_existe(banco) -> None:
    """Retorna None quando nenhum registro é encontrado."""
    banco.cursor.fetchone.return_value = None

    assert buscar_usuario("Pessoa Inexistente") is None


def test_buscar_usuario_conecta_em_usuarios_db_quando_chamado(banco) -> None:
    """Abre conexão com o arquivo `usuarios.db`."""
    buscar_usuario("Maria")

    banco.connect.assert_called_once_with("usuarios.db")


def test_buscar_usuario_executa_consulta_parametrizada_quando_chamado(banco) -> None:
    """Executa a consulta com o nome como parâmetro."""
    buscar_usuario("Maria")

    banco.cursor.execute.assert_called_once_with(SQL_BUSCA, ("Maria",))


def test_buscar_usuario_fecha_conexao_quando_consulta_termina(banco) -> None:
    """Fecha a conexão após a consulta bem-sucedida."""
    buscar_usuario("Maria")

    banco.connection.close.assert_called_once_with()


@pytest.mark.xfail(
    strict=True,
    reason="buscar_usuario não usa try/finally e vaza a conexão em caso de erro",
)
def test_buscar_usuario_fecha_conexao_quando_consulta_falha(banco) -> None:
    """Fecha a conexão mesmo quando `execute` lança exceção."""
    banco.cursor.execute.side_effect = sqlite3.OperationalError("falha")

    with pytest.raises(sqlite3.OperationalError):
        buscar_usuario("Maria")

    banco.connection.close.assert_called_once_with()


def test_buscar_usuario_propaga_erro_quando_consulta_falha(banco) -> None:
    """Propaga o erro do banco ao chamador."""
    banco.cursor.execute.side_effect = sqlite3.OperationalError("falha")

    with pytest.raises(sqlite3.OperationalError):
        buscar_usuario("Maria")


def test_buscar_usuario_trata_nome_como_parametro_quando_entrada_maliciosa(banco) -> None:
    """Passa entrada maliciosa apenas como parâmetro, nunca no SQL."""
    payload = "' OR '1'='1"

    buscar_usuario(payload)

    banco.cursor.execute.assert_called_once_with(SQL_BUSCA, (payload,))


@pytest.mark.parametrize("nome", ["", None])
def test_buscar_usuario_repassa_nome_quando_vazio_ou_none(banco, nome) -> None:
    """Repassa nomes vazios ou None como parâmetro, sem erro."""
    buscar_usuario(nome)

    banco.cursor.execute.assert_called_once_with(SQL_BUSCA, (nome,))


@pytest.fixture
def client():
    """Cliente de teste do Flask."""
    return app.test_client()


def test_consultar_usuario_retorna_200_quando_nome_informado(client) -> None:
    """A rota responde 200 com mensagem de conclusão."""
    with patch("usuario.buscar_usuario"):
        resposta = client.get("/usuario?nome=Maria")

    assert (resposta.status_code, resposta.get_data(as_text=True)) == (
        200,
        "Busca concluída",
    )


def test_consultar_usuario_repassa_nome_quando_informado(client) -> None:
    """A rota repassa o parâmetro `nome` para `buscar_usuario`."""
    with patch("usuario.buscar_usuario") as buscar:
        client.get("/usuario?nome=Maria")

    buscar.assert_called_once_with("Maria")


def test_consultar_usuario_retorna_400_quando_nome_ausente(client) -> None:
    """A rota responde 400 quando `nome` não é informado."""
    resposta = client.get("/usuario")

    assert resposta.status_code == 400
