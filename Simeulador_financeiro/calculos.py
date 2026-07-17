def juros_compostos(valor_inicial, aporte, taxa_anual, meses, aporte_no_inicio=True):
    """Calcula a evolução patrimonial exata trazendo a taxa equivalente mensal real."""
    taxa_mensal = (1 + taxa_anual) ** (1 / 12) - 1
    patrimonio = valor_inicial
    total_investido = valor_inicial
    historico = []

    for mes in range(1, meses + 1):
        if aporte_no_inicio:
            patrimonio += aporte
            patrimonio *= (1 + taxa_mensal)
        else:
            patrimonio *= (1 + taxa_mensal)
            patrimonio += aporte

        total_investido += aporte
        historico.append({
            "mes": mes,
            "patrimonio": round(patrimonio, 2)
        })

    rendimento_total = patrimonio - total_investido

    return {
        "valor_final": round(patrimonio, 2),
        "total_investido": round(total_investido, 2),
        "rendimento_total": round(rendimento_total, 2),
        "historico": historico,
        "taxa_mensal": taxa_mensal
    }
