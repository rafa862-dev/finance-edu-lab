import os
from datetime import datetime
from inflacao import calcular_valor_real
from utils import formatar_moeda

def exibir_tabela_evolucao(resultados):
    """Exibe no terminal a evolução mês a mês do cenário Moderado."""
    print("\n" + "="*45)
    print("      EVOLUÇÃO DO PATRIMÔNIO MÊS A MÊS      ")
    print("="*45)
    
    historico = resultados["Moderado"]["historico"]
    print(f"{'Mês':<8} | {'Patrimônio Acumulado':<25}")
    print("-" * 45)
    
    for registro in historico:
        mes = registro["mes"]
        patrimonio = registro["patrimonio"]
        print(f"Mês {mes:<4} | {formatar_moeda(patrimonio)}")
    
    print("="*45)

def exportar_relatorio_txt(valor_inicial, aporte, meses, resultados, taxa_inflacao):
    """Gera um arquivo .txt exclusivo dentro da pasta dados_simulacoes."""
    nome_pasta = "dados_simulacoes"
    os.makedirs(nome_pasta, exist_ok=True)
    
    carimbo_tempo = datetime.now().strftime("%Y%m%d_%H%M%S")
    nome_arquivo = f"simulacao_{carimbo_tempo}.txt"
    caminho_completo = os.path.join(nome_pasta, nome_arquivo)
    
    with open(caminho_completo, "w", encoding="utf-8") as arquivo:
        arquivo.write("==================================================\n")
        arquivo.write("         RELATÓRIO DE SIMULAÇÃO FINANCEIRA       \n")
        arquivo.write(f"  Gerado em: {datetime.now().strftime('%d/%m/%Y às %H:%M:%S')}\n")
        arquivo.write("==================================================\n\n")
        
        arquivo.write("--- DADOS DE ENTRADA ---\n")
        arquivo.write(f"Patrimônio Inicial: {formatar_moeda(valor_inicial)}\n")
        arquivo.write(f"Aporte Mensal:      {formatar_moeda(aporte)}\n")
        arquivo.write(f"Prazo Total:        {meses} meses\n")
        arquivo.write(f"Inflação Considerada: {taxa_inflacao * 100:.2f}% a.a.\n\n")
        
        arquivo.write("--- RESULTADOS POR CENÁRIO ---\n")
        
        for nome, valor in resultados.items():
            v_final = valor['valor_final']
            v_real = calcular_valor_real(v_final, meses, taxa_inflacao)
            
            arquivo.write(f"\n> Cenário {nome}:\n")
            arquivo.write(f"  Valor Bruto Acumulado: {formatar_moeda(v_final)}\n")
            arquivo.write(f"  Poder de Compra Real:  {formatar_moeda(v_real)}\n")
            
        arquivo.write("\n==================================================\n")
    
    print(f"\n💾 [SUCESSO] Relatório salvo em: '{nome_pasta}/{nome_arquivo}'")

def exportar_relatorio_csv(resultados):
    """Gera uma planilha .csv adaptada para o padrão do Excel brasileiro."""
    nome_pasta = "dados_simulacoes"
    os.makedirs(nome_pasta, exist_ok=True)
    
    carimbo_tempo = datetime.now().strftime("%Y%m%d_%H%M%S")
    nome_arquivo = f"evolucao_{carimbo_tempo}.csv"
    caminho_completo = os.path.join(nome_pasta, nome_arquivo)
    
    historico = resultados["Moderado"]["historico"]
    
    with open(caminho_completo, "w", encoding="utf-8") as arquivo:
        arquivo.write("Mes;Patrimonio Acumulado (R$)\n")
        
        for registro in historico:
            mes = registro["mes"]
            patrimonio = registro["patrimonio"]
            # CORRIGIDO: Transforma o ponto decimal em vírgula para o Excel Brasil ler como moeda
            valor_excel = f"{patrimonio:.2f}".replace(".", ",")
            arquivo.write(f"{mes};{valor_excel}\n")
            
    print(f"\n📊 [SUCESSO] Planilha Excel (.csv) gerada com sucesso padrão brasileiro!")
    print(f"   📄 Salva em: '{nome_pasta}/{nome_arquivo}'")
