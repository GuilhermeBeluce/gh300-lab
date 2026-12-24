import pytest

from calc import calcular_media


def test_calcular_media_retorna_media_aritmetica():
    assert calcular_media([1, 2, 3, 4]) == 2.5


def test_calcular_media_levanta_erro_quando_lista_vazia():
    with pytest.raises(ValueError):
        calcular_media([])
