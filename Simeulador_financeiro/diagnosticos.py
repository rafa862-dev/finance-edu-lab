from utils import formatar_moeda

def executar_diagnostico():
    """Faz perguntas de comportamento financeiro e entrega indicadores de saúde."""
    print("\n" + "🩺"*20)
    print("       CHECK-UP & DIAGNÓSTICO FINANCEIRO       ")
    print("🩺"*20)
    
    try:
        renda = float(input("Qual é a sua renda mensal média? R$ "))
        if renda <= 0:
            print("Renda precisa ser maior que zero."); return
            
        guardado = float(input("Quanto você consegue economizar/investir por mês? R$ "))
        reserva = float(input("Qual o valor TOTAL que você tem guardado para emergências hoje? R$ "))
        
        # 1. Indicador de Capacidade de Poupança (Regra ideal de mercado: guardar 20%)
        percentual_poupanca = (guardado / renda) * 100
        
        # 2. Indicador de Reserva (Ideal: cobrir pelo menos 6 meses de renda)
        meses_cobertos = reserva / renda if reserva > 0 else 0
        
        print("\n====================================")
        print("         RESULTADO DO CHECK-UP       ")
        print("====================================")
        print(f"📈 Capacidade de Poupança: {percentual_poupanca:.1f}% da sua renda.")
        print(f"🛡️ Sua Reserva de Emergência cobre: {meses_cobertos:.1f} meses de custo de vida.")
        
        # Análise de Perfil Educativo
        print("\n📊 AVALIAÇÃO DE INDICADORES:")
        if meses_cobertos < 3:
            print("🚨 Alerta de Reserva: Foco total em construir sua base de segurança.")
            print("   Especialistas sugerem focar em ativos de alta liquidez (saque rápido).")
        else:
            print("✅ Segurança Forte: Sua reserva de emergência está saudável!")
            
        if percentual_poupanca >= 20:
            print("⭐ Excelente hábito de poupança! Continue consistente.")
        else:
            print("⚠️ Capacidade de Poupança Moderada: Tente rever gastos fixos para poupar mais.")
        print("====================================")
        
    except ValueError:
        print("\n❌ Por favor, insira números válidos para o diagnóstico.")
