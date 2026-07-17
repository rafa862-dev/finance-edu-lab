def exibir_aula_cdi():
    """Mostra uma explicação rápida sobre o CDI no terminal."""
    print("\n" + "=" * 45)
    print("        📚 O QUE É O CDI (E POR QUE IMPORTA?) ")
    print("=" * 45)
    print("CDI significa Certificado de Depósito Interbancário.")
    print("É a taxa de juros que os bancos cobram entre si")
    print("quando emprestam dinheiro uns para os outros por apenas 1 dia.")
    print("\n 💡 POR QUE ISSO AFETA SEU BOLSO?")
    print("Ela anda colada com a Taxa Selic. Quando você investe em")
    print("um CDB de banco que rende '100% do CDI', significa que")
    print("seu dinheiro vai render quase exatamente a taxa básica de juros.")
    print("="*45)

def rodar_quiz():
    """Executa um jogo de perguntas e respostas educativas no terminal."""
    print("\n" + "?" * 45)
    print("          🧠 DESAFIO QUIZ FINANCEIRO         ")
    print("?" * 45)

    pergunta = (
        "Se a taxa de inflação do país subir mais rápido que o\n"
        "rendimento dos seus investimentos, o que acontece?"
    )
    opcoes = [
        "A) Seu patrimônio continua crescendo com o mesmo poder de compra.",
        "B) Seu dinheiro perde poder de compra real (você compra menos coisas no futuro).",
        "C) O banco é obrigado a cobrir o seu prejuízo automaticamente."
    ]

    print(pergunta)
    for opcao in opcoes:
        print(opcao)

    resposta = input("\nQual é a sua resposta (A, B ou C)? ").strip().upper()
    
    if resposta == "B":
        print("\n✅ RETORNO: Resposta CORRETA! Você entendeu o conceito de inflação!")
        print("Não basta o dinheiro render, ele precisa render ACIMA da inflação.")
    elif resposta in ["A", "C"]:
        print("\n❌ RETORNO: Errado! A resposta correta era a B.")
        print("A inflação corrói o valor do dinheiro se os juros não vencerem ela.")
    else:
        print("\n❌ Opção inválida digitada no quiz.")
    print("?"*45)

# ==============================================================================
# 🧠 BANCO DE DADOS EXPANDIDO PARA A WEB (FASTAPI)
# ==============================================================================

PERGUNTAS_QUIZ = {
    1: {
        "pergunta": "Se o CDI do país subir, o que geralmente acontece com o rendimento de um CDB 100% CDI?",
        "opcoes": ["A) O rendimento diminui.", "B) O rendimento aumenta.", "C) O rendimento fica travado em zero."],
        "correta": "B"
    },
    2: {
        "pergunta": "O que a inflação (IPCA) faz com o seu dinheiro guardado embaixo do colchão ao longo dos anos?",
        "opcoes": ["A) Aumenta o valor de compra dele.", "B) Mantém o poder de compra intacto.", "C) Corrói o poder de compra real (compra menos coisas)."],
        "correta": "C"
    },
    3: {
        "pergunta": "De acordo com especialistas, qual deve ser o tamanho ideal de uma Reserva de Emergência para um trabalhador?",
        "opcoes": ["A) De 3 a 6 meses do seu custo de vida mensal.", "B) Exatamente R$ 500 reais, independentemente do gasto.", "C) Não é necessário ter reserva se tiver cartão de crédito."],
        "correta": "A"
    },
    4: {
        "pergunta": "O que são Juros Compostos no mundo dos investimentos?",
        "opcoes": ["A) Um imposto cobrado pelo governo sobre a poupança.", "B) Juros calculados apenas em cima do valor que você colocou no primeiro dia.", "C) Juros sobre juros (o seu rendimento rende mais juros a cada mês)."],
        "correta": "C"
    },
    5: {
        "pergunta": "Qual é a principal diferença entre um Ativo e um Passivo financeiro na organização do seu orçamento?",
        "opcoes": ["A) Ativos colocam dinheiro no seu bolso; Passivos tiram dinheiro do seu bolso.", "B) Ativos são dívidas de longo prazo; Passivos são dinheiro em conta corrente.", "C) Não há diferença, ambos significam a mesma coisa no banco."],
        "correta": "A"
    }
}

def obter_pergunta_do_quiz(numero_pergunta: int):
    """Busca os dados de uma pergunta específica pelo número para a API da Web."""
    return PERGUNTAS_QUIZ.get(numero_pergunta, None)
    