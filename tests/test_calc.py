import pytest

from calc import calcular_media


@pytest.mark.parametrize(
    ("valores", "resultado_esperado"),
    [
        ([7], 7.0),
        ([-2, -4], -3.0),
        ([0.5, 1.5], 1.0),
    ],
)
def test_calcular_media_retorna_media_quando_lista_tem_valores(
    valores: list[float], resultado_esperado: float
) -> None:
    """Calcula a média de listas unitárias, negativas e fracionárias."""
    assert calcular_media(valores) == resultado_esperado


def test_calcular_media_retorna_media_aritmetica():
    assert calcular_media([1, 2, 3, 4]) == 2.5


def test_calcular_media_retorna_negativo_quando_valores_sao_negativos():
    assert calcular_media([-5, -3]) == -4.0


def test_calcular_media_levanta_erro_quando_lista_vazia():
    with pytest.raises(ValueError):
        calcular_media([])
