from calculos import juros_compostos



def calcular_objetivo(
    objetivo,
    valor_atual,
    aporte,
    anos
):
    meses = anos * 12
    resultado = juros_compostos(
        valor_atual,
        aporte,
        0.10,
        meses
    )

    print("Objetivo:", objetivo)

    print(
        "Valor Estimado:",
        round(resultado["valor_final"],2)
    )