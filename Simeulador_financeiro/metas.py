import math
from config import CENARIOS

def calcular_aporte_para_meta(valor_meta, valor_inicial, meses):
    """Calcula o aporte mensal necessário para atingir uma meta usando o cenário Moderado."""
    taxa_anual = CENARIOS["Moderado"]
    taxa_mensal = (1 + taxa_anual) ** (1 / 12) - 1
    
    rendimento_inicial = valor_inicial * ((1 + taxa_mensal) ** meses)
    valor_restante = valor_meta - rendimento_inicial
    
    if valor_restante <= 0:
        return 0.0
        
    aporte_necessario = valor_restante * (taxa_mensal / (((1 + taxa_mensal) ** meses) - 1))
    return round(aporte_necessario, 2)

def calcular_tempo_para_meta(valor_meta, valor_inicial, aporte_mensal):
    """Calcula quantos meses serão necessários para atingir uma meta com um aporte fixo."""
    taxa_anual = CENARIOS["Moderado"]
    taxa_mensal = (1 + taxa_anual) ** (1 / 12) - 1
    
    if valor_inicial >= valor_meta:
        return 0
        
    numerador = valor_meta * taxa_mensal + aporte_mensal * (1 + taxa_mensal)
    denominador = valor_inicial * taxa_mensal + aporte_mensal * (1 + taxa_mensal)
    
    try:
        meses_necessarios = math.log(numerador / denominador) / math.log(1 + taxa_mensal)
        return math.ceil(meses_necessarios)
    except (ValueError, ZeroDivisionError):
        raise ValueError("O aporte mensal é muito baixo para vencer os juros da meta.")
