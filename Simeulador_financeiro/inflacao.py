def calcular_valor_real(valor_nominal, meses, taxa_inflacao_anual):
    """
    Desconta a inflação informada pelo usuário do valor final nominal
    para descobrir o poder de compra real.
    """
    if taxa_inflacao_anual == 0:
        return valor_nominal
        
    taxa_inflacao_mensal = (1 + taxa_inflacao_anual) ** (1 / 12) - 1
    valor_real = valor_nominal / ((1 + taxa_inflacao_mensal) ** meses)
    return valor_real
