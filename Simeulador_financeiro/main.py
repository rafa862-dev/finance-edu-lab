import sys
import os  # <- IMPORTANTE: adicionado para limpar o terminal
from menu import menu_principal
from simulacoes import criar_cenarios
from graficos import criar_grafico
from validacoes import validar_valor, validar_meses, validar_taxa
from relatorios import exibir_tabela_evolucao, exportar_relatorio_txt, exportar_relatorio_csv
from inflacao import calcular_valor_real
from utils import formatar_moeda
from historico import salvar_simulacao_json
from metas import calcular_aporte_para_meta, calcular_tempo_para_meta
from educacao import exibir_aula_cdi, rodar_quiz
from diagnosticos import executar_diagnostico

def limpar_terminal():
    """Limpa a tela do terminal para a navegação ficar limpa e sem bugs de input."""
    # Executa 'cls' no Windows ou 'clear' no Mac/Linux
    os.system('cls' if os.name == 'nt' else 'clear')

# Inicializa o sistema com a tela limpa
limpar_terminal()

while True:
    try:
        opcao = menu_principal()

        if opcao == "1":
            # --- MÓDULO 1: SIMULAÇÃO TRADICIONAL ---
            print("\n--- 📊 SIMULAÇÃO DE INVESTIMENTO ---")
            valor_inicial = float(input("Quanto você já possui? R$ "))
            validar_valor(valor_inicial)

            aporte = float(input("Quanto você investirá por mês? R$ "))
            validar_valor(aporte)

            meses = int(input("Por quantos meses? "))
            validar_meses(meses)

            print("\nQuando o aporte mensal será realizado?")
            print(" 1 - No início do mês")
            print(" 2 - No fim do mês")
            opcao_aporte = input("Escolha (1 ou 2): ")
            aporte_no_inicio = True if opcao_aporte == "1" else False

            print("\nQual rentabilidade deseja simular?")
            print(" 1 - Usar cenários padrão (8%, 10% e 12% a.a.)")
            print(" 2 - Digitar uma taxa anual personalizada")
            opcao_taxa = input("Escolha (1 ou 2): ")
            
            taxa_custom = None
            if opcao_taxa == "2":
                taxa_digitada = float(input("Digite a taxa anual desejada (ex: 11.5 para 11,5%): "))
                validar_taxa(taxa_digitada)
                taxa_custom = taxa_digitada / 100

            print("\nDeseja considerar o impacto da inflação no poder de compra?")
            print(" 1 - Sim (Digitar taxa anual)")
            print(" 2 - Não (Simulação apenas em Valor Bruto)")
            opcao_inf = input("Escolha (1 ou 2): ")
            
            taxa_inflacao = 0.0
            if opcao_inf == "1":
                inf_digitada = float(input("Informe a inflação anual estimada (%): "))
                validar_taxa(inf_digitada)
                taxa_inflacao = inf_digitada / 100

            resultados = criar_cenarios(valor_inicial, aporte, meses, aporte_no_inicio, taxa_custom)

            print("\n====================================")
            print("       RESULTADOS DA SIMULAÇÃO")
            print("====================================")
            for nome, valor in resultados.items():
                v_final = valor['valor_final']
                v_real = calcular_valor_real(v_final, meses, taxa_inflacao)
                
                print(f"\n📈 Cenário {nome}:")
                print(f"   Valor Bruto Acumulado: {formatar_moeda(v_final)}")
                if taxa_inflacao > 0:
                    print(f"   Poder de Compra Real:  {formatar_moeda(v_real)}")

            exibir_tabela_evolucao(resultados)
            criar_grafico(resultados)

            # --- SALVAMENTO EM JSON ---
            print("\n💾 Deseja indexar essa simulação no seu histórico digital (JSON)?")
            salvar_json = input("Digite 'S' para Sim ou qualquer tecla para pular: ").strip().upper()
            
            if salvar_json == "S":
                dados_para_salvar = {
                    "tipo": "Simulacao",
                    "valor_inicial": valor_inicial,
                    "aporte": aporte,
                    "meses": meses,
                    "taxa_inflacao_anual": taxa_inflacao,
                    "resultados_brutos": {nome: cenario["valor_final"] for nome, cenario in resultados.items()}
                }
                salvar_simulacao_json(dados_para_salvar)

            # --- SALVAMENTO EM TXT ---
            print("\n📄 Deseja exportar o relatório resumido em arquivo de texto (.txt)?")
            salvar_txt = input("Digite 'S' para Sim ou qualquer tecla para pular: ").strip().upper()
            
            if salvar_txt == "S":
                exportar_relatorio_txt(valor_inicial, aporte, meses, resultados, taxa_inflacao)

            # --- SALVAMENTO EM EXCEL / CSV ---
            print("\n📊 Deseja exportar a planilha do Excel (.csv) com a evolução mês a mês?")
            salvar_csv = input("Digite 'S' para Sim ou qualquer tecla para pular: ").strip().upper()
            
            if salvar_csv == "S":
                exportar_relatorio_csv(resultados)

            input("\nSimulação concluída! Pressione Enter para voltar ao menu...")
            limpar_terminal()

        elif opcao == "2":
            # --- MÓDULO 2: PLANEJAMENTO DE METAS ---
            print("\n--- 🎯 METAS FINANCEIRAS ---")
            print(" 1 - Descobrir o Aporte Mensal Necessário")
            print(" 2 - Descobrir o Tempo Necessário")
            sub_opcao = input("Escolha (1 ou 2): ").strip()
            
            if sub_opcao == "1":
                valor_meta = float(input("Qual é o valor total da sua meta? R$ "))
                validar_valor(valor_meta)
                valor_inicial = float(input("Quanto você já tem para começar? R$ "))
                validar_valor(valor_inicial)
                meses = int(input("Por quantos meses você quer investir? "))
                validar_meses(meses)

                aporte_necessario = calcular_aporte_para_meta(valor_meta, valor_inicial, meses)
                print("\n====================================")
                print(f"👉 Parcela Mensal Necessária: {formatar_moeda(aporte_necessario)}")
                print("====================================")
                
            elif sub_opcao == "2":
                valor_meta = float(input("Qual é o valor total da sua meta? R$ "))
                validar_valor(valor_meta)
                valor_inicial = float(input("Quanto você já tem para começar? R$ "))
                validar_valor(valor_inicial)
                aporte_mensal = float(input("Quanto você pode investir por mês? R$ "))
                validar_valor(aporte_mensal)

                total_meses = calcular_tempo_para_meta(valor_meta, valor_inicial, aporte_mensal)
                print("\n====================================")
                print(f"👉 Tempo Estimado: {total_meses} meses")
                print(f"⏳ Equivalente a: {total_meses // 12} ano(s) e {total_meses % 12} mês(es).")
                print("====================================")
            
            input("\nPressione Enter para voltar ao menu principal...")
            limpar_terminal()

        elif opcao == "3":
            # --- MÓDULO 3: EDUCAÇÃO FINANCEIRA ---
            print("\n--- 📚 EDUCAÇÃO FINANCEIRA ---")
            print(" 1 - Aula Rápida: O que é o CDI?")
            print(" 2 - Jogar Quiz de Conhecimento")
            escolha_edu = input("Escolha (1 ou 2): ").strip()
            
            if escolha_edu == "1":
                exibir_aula_cdi()
            elif escolha_edu == "2":
                rodar_quiz()
            
            input("\nPressione Enter para voltar ao menu principal...")
            limpar_terminal()

        elif opcao == "4":
            # --- MÓDULO 4: DIAGNÓSTICO FINANCEIRO ---
            executar_diagnostico()
            
            input("\nPressione Enter para voltar ao menu principal...")
            limpar_terminal()

        elif opcao == "5":
            # --- MÓDULO 5: HISTÓRICO DE SIMULAÇÕES ---
            print("\n--- 📂 HISTÓRICO DE SIMULAÇÕES ---")
            from pathlib import Path
            if Path("dados/historico.json").exists():
                print("🎉 Seu arquivo de registros históricos (JSON) está ativo e coletando dados!")
                print("Nas próximas sprints, faremos a leitura na tela desses registros antigos.")
            else:
                print("Ainda não há registros salvos. Faça uma simulação e salve em JSON para ativar!")
            
            input("\nPressione Enter para voltar ao menu principal...")
            limpar_terminal()

        elif opcao == "0":
            print("\n👋 Obrigado por usar a Plataforma Financeira Educacional. Até logo!")
            sys.exit()

        else:
            print("\n❌ Opção inválida. Escolha uma das opções listadas no menu.")
            input("\nPressione Enter para tentar novamente...")
            limpar_terminal()

    except ValueError as erro:
        print(f"\n❌ Erro de Entrada: {erro}")
        print("A operação foi cancelada. Tente novamente inserindo dados válidos.")
        input("\nPressione Enter para voltar ao menu...")
        limpar_terminal()
