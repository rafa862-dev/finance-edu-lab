def menu_principal():
    """Exibe o menu da plataforma educacional financeira."""
    print("\n" + "=" * 40)
    print(f"    PLATAFORMA FINANCEIRA EDUCACIONAL")
    print("=" * 40)
    print(" 1 - Simular Investimento (Cenários)")
    print(" 2 - Planejar Meta (Aporte ou Tempo)")
    print(" 3 - Educação Financeira & Quiz")
    print("4- Diagnóstico Perfil Financeiro")
    print(" 5 - Ver Histórico de Simulações")
    print(" 0 - Sair do Sistema")
    print("=" * 40)
    
    return input("Escolha uma opção: ").strip()
