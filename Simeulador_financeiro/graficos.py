import matplotlib.pyplot as plt

def criar_grafico(resultados):
    """Gera o gráfico de barras comparando o valor final de cada cenário."""
    nomes = list(resultados.keys())
    valores = [cenario["valor_final"] for cenario in resultados.values()]

    # Define cores automáticas para até 4 cenários (incluindo o personalizado)
    cores = ['#2ecc71', '#3498db', '#e67e22', '#9b59b6']
    
    plt.bar(nomes, valores[:len(cores)], color=cores[:len(nomes)])
    plt.title("Cenários de Investimento - Valor Final")
    plt.ylabel("Valor final (R$)")
    plt.grid(axis='y', linestyle='--', alpha=0.7)
    plt.show()

