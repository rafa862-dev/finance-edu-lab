from calculos import juros_compostos
from config import CENARIOS

def criar_cenarios(valor_inicial, aporte, meses, aporte_no_inicio=True, taxa_personalizada=None):
    """Cria os cenários padrão do config.py e adiciona um personalizado se fornecido."""
    resultados = {}
    
    # 1. Varre os cenários fixados no arquivo de configuração
    for nome, taxa in CENARIOS.items():
        valor = juros_compostos(valor_inicial, aporte, taxa, meses, aporte_no_inicio)
        resultados[nome] = valor

    # 2. Insere a taxa digitada pelo usuário, caso ele queira simular algo específico
    if taxa_personalizada is not None:
        valor_custom = juros_compostos(valor_inicial, aporte, taxa_personalizada, meses, aporte_no_inicio)
        resultados["Personalizado"] = valor_custom

    return resultados