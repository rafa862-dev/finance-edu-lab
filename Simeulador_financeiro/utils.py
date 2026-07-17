def formatar_moeda(valor):
    """Transforma qualquer número float no padrão monetário brasileiro R$ 1.234,56"""
    texto = f"R$ {valor:,.2f}"
    # Substituição segura usando caractere temporário
    texto = texto.replace(",", "X").replace(".", ",").replace("X", ".")
    return texto
