import unittest
from unittest.mock import MagicMock, patch

from usuario import buscar_usuario


class TestBuscarUsuario(unittest.TestCase):
    @patch("sqlite3.connect")
    def test_buscar_usuario_retorna_usuario_encontrado(self, mock_connect):
        mock_connection = MagicMock()
        mock_cursor = MagicMock()
        mock_connect.return_value = mock_connection
        mock_connection.cursor.return_value = mock_cursor
        mock_cursor.fetchone.return_value = (1, "Maria")

        resultado = buscar_usuario("Maria")

        mock_connect.assert_called_once_with("usuarios.db")
        mock_cursor.execute.assert_called_once_with(
            "SELECT * FROM usuarios WHERE nome = ?", ("Maria",)
        )
        mock_connection.close.assert_called_once_with()
        self.assertEqual(resultado, (1, "Maria"))

    @patch("sqlite3.connect")
    def test_buscar_usuario_retorna_none_quando_nao_encontrado(self, mock_connect):
        mock_connection = MagicMock()
        mock_cursor = MagicMock()
        mock_connect.return_value = mock_connection
        mock_connection.cursor.return_value = mock_cursor
        mock_cursor.fetchone.return_value = None

        resultado = buscar_usuario("Pessoa Inexistente")

        mock_cursor.execute.assert_called_once_with(
            "SELECT * FROM usuarios WHERE nome = ?", ("Pessoa Inexistente",)
        )
        mock_connection.close.assert_called_once_with()
        self.assertIsNone(resultado)


if __name__ == "__main__":
    unittest.main()
