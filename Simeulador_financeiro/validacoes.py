def validar_valor(valor):
    """Garante que valores monetários ou aportes não sejam negativos."""
    if valor < 0:
        raise ValueError("O valor informado não pode ser negativo.")

def validar_meses(meses):
    """Garante que prazos sejam maiores que zero."""
    if meses <= 0:
        raise ValueError("O prazo em meses deve ser maior que zero.")

def validar_taxa(taxa):
    """Garante que taxas de juros ou inflação não sejam negativas."""
    if taxa < 0:
        raise ValueError("A taxa informada não pode ser negativa.")

