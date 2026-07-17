import json
import os
from pathlib import Path

# Define o caminho dentro da pasta de dados
PASTA_DADOS = Path("dados")
ARQUIVO_JSON = PASTA_DADOS / "historico.json"

def salvar_simulacao_json(dados_simulacao):
    """Salva a simulação atual de forma opcional dentro de um arquivo JSON estruturado."""
    # Garante que a pasta 'dados' exista
    os.makedirs(PASTA_DADOS, exist_ok=True)
    
    # Se o arquivo já existir, carrega a lista atual
    if ARQUIVO_JSON.exists():
        try:
            with open(ARQUIVO_JSON, "r", encoding="utf-8") as f:
                historico = json.load(f)
        except json.JSONDecodeError:
            historico = []
    else:
        historico = []
        
    # Adiciona a nova simulação na lista
    historico.append(dados_simulacao)
    
    # Salva de volta no arquivo de forma organizada (indentada)
    with open(ARQUIVO_JSON, "w", encoding="utf-8") as f:
        json.dump(historico, f, indent=4, ensure_ascii=False)
        
    print(f"\n💾 [JSON] Dados indexados com sucesso em '{ARQUIVO_JSON}'!")
