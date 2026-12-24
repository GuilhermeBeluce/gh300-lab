def calcular_media(valores: list[float]) -> float:
    """Calcula a média aritmética de uma lista de números.

    Args:
        valores: Números cuja média será calculada.

    Returns:
        A média aritmética dos valores.

    Raises:
        ValueError: Se a lista estiver vazia.
    """
    if not valores:
        raise ValueError("A lista de valores não pode estar vazia")
    return sum(valores) / len(valores)
