import os
import json
from datetime import datetime
from fastapi import FastAPI, HTTPException
from fastapi.responses import FileResponse, HTMLResponse
from pydantic import BaseModel

# Seus motores originais em Python - 100% integrados!
from simulacoes import criar_cenarios
from inflacao import calcular_valor_real
from relatorios import exportar_relatorio_csv
from metas import calcular_aporte_para_meta, calcular_tempo_para_meta
from educacao import obter_pergunta_do_quiz

app = FastAPI(
    title="API FinLab 1.0 - Completa & Unificada",
    description="Backend oficial com todas as funções (Simulador, Metas, Quiz, Histórico e Downloads).",
    version="1.0"
)

ARQUIVO_HISTORICO = os.path.join("dados", "historico.json")

# Classes de validação de dados para o /docs e para as rotas POST
class SimulacaoEntrada(BaseModel):
    valor_inicial: float
    aporte: float
    meses: int
    taxa_inflacao_anual: float = 0.0

class QuizRespostaEntrada(BaseModel):
    numero_pergunta: int
    resposta: str

@app.get("/", response_class=HTMLResponse)
def api_pagina_inicial():
    caminho_html = os.path.join("frontend", "index.html")
    if os.path.exists(caminho_html):
        with open(caminho_html, "r", encoding="utf-8") as f:
            return f.read()
    return "<h1>Servidor Web Ativo!</h1><p>Pasta 'frontend' ou arquivo 'index.html' não encontrados.</p>"

# ==============================================================================
# 📊 ROTA 1: SIMULAÇÃO + INFLAÇÃO + SALVAMENTO AUTOMÁTICO
# ==============================================================================
@app.post("/simular")
def api_simular(dados: SimulacaoEntrada):
    if dados.valor_inicial < 0 or dados.aporte < 0 or dados.meses <= 0:
        raise HTTPException(status_code=400, detail="Dados inválidos.")
    
    resultados = criar_cenarios(dados.valor_inicial, dados.aporte, dados.meses, True, None)
    inflacao_decimal = dados.taxa_inflacao_anual / 100 if dados.taxa_inflacao_anual else 0.0
    
    os.makedirs("dados", exist_ok=True)
    historico = json.load(open(ARQUIVO_HISTORICO, "r", encoding="utf-8")) if os.path.exists(ARQUIVO_HISTORICO) else []
    historico.append({
        "data": datetime.now().strftime("%d/%m/%Y %H:%M"),
        "valor_inicial": dados.valor_inicial,
        "aporte": dados.aporte,
        "meses": dados.meses,
        "inflacao": dados.taxa_inflacao_anual
    })
    json.dump(historico, open(ARQUIVO_HISTORICO, "w", encoding="utf-8"), indent=4, ensure_ascii=False)

    resposta = {}
    for nome, cenario in resultados.items():
        v_final_bruto = cenario["valor_final"]
        v_real_descontado = calcular_valor_real(v_final_bruto, dados.meses, inflacao_decimal)
        resposta[nome] = {
            "valor_final_bruto": v_final_bruto,
            "poder_de_compra_real": round(v_real_descontado, 2),
            "total_investido": cenario["total_investido"],
            "rendimento_puro": cenario["rendimento_total"]
        }
    return resposta

# ==============================================================================
# 🎯 ROTA 2: METAS VOLTOU PARA O /DOCS!
# ==============================================================================
@app.get("/metas/aporte")
def api_meta_aporte(valor_meta: float, valor_inicial: float, meses: int):
    """Descobre a parcela mensal necessária para atingir um objetivo."""
    if valor_meta <= 0 or valor_inicial < 0 or meses <= 0:
        raise HTTPException(status_code=400, detail="Valores ou prazos inválidos.")
    aporte_necessario = calcular_aporte_para_meta(valor_meta, valor_inicial, meses)
    return {"aporte_mensal_necessario": aporte_necessario}

@app.get("/metas/tempo")
def api_meta_tempo(valor_meta: float, valor_inicial: float, aporte_mensal: float):
    """Descobre o tempo necessário em meses para bater uma meta."""
    if valor_meta <= 0 or valor_inicial < 0 or aporte_mensal <= 0:
        raise HTTPException(status_code=400, detail="Valores ou aportes inválidos.")
    total_meses = calcular_tempo_para_meta(valor_meta, valor_inicial, aporte_mensal)
    return {"meses_necessarios": total_meses, "anos_equivalentes": total_meses // 12, "meses_restantes": total_meses % 12}

# ==============================================================================
# 📚 ROTA 3: QUIZ DE EDUCAÇÃO
# ==============================================================================
@app.get("/quiz/pergunta")
def api_obter_pergunta(numero_pergunta: int):
    pergunta_dados = obter_pergunta_do_quiz(numero_pergunta)
    if not pergunta_dados:
        raise HTTPException(status_code=404, detail="Pergunta não existe.")
    return {"id": numero_pergunta, "pergunta": pergunta_dados["pergunta"], "opcoes": pergunta_dados["opcoes"]}

@app.post("/quiz/responder")
def api_responder_quiz(dados: QuizRespostaEntrada):
    pergunta_dados = obter_pergunta_do_quiz(dados.numero_pergunta)
    if not pergunta_dados:
        raise HTTPException(status_code=404, detail="Pergunta inválida.")
    if dados.resposta.strip().upper() == pergunta_dados["correta"]:
        return {"resultado": "Correto!", "mensagem": "Parabéns! Você domina o assunto."}
    return {"resultado": "Incorreto", "mensagem": "Que pena! Estude um pouco mais."}

# ==============================================================================
# 📂 ROTA 4: LISTAR HISTÓRICO
# ==============================================================================
@app.get("/historico/listar")
def api_listar_historico():
    if not os.path.exists(ARQUIVO_HISTORICO):
        return []
    try:
        with open(ARQUIVO_HISTORICO, "r", encoding="utf-8") as f:
            return json.load(f)
    except json.JSONDecodeError:
        return []

# ==============================================================================
# 📥 ROTA 5: DOWNLOAD DO EXCEL
# ==============================================================================
@app.get("/baixar/excel")
def api_baixar_excel(valor_inicial: float, aporte: float, meses: int):
    resultados = criar_cenarios(valor_inicial, aporte, meses, aporte_no_inicio=True)
    exportar_relatorio_csv(resultados)
    pasta = "dados_simulacoes"
    if os.path.exists(pasta):
        arquivos = [os.path.join(pasta, f) for f in os.listdir(pasta) if f.endswith('.csv')]
        if arquivos:
            arquivo_recente = max(arquivos, key=os.path.getctime)
            return FileResponse(path=arquivo_recente, filename="evolucao_patrimonial.csv", media_type="text/csv")
    raise HTTPException(status_code=500, detail="Erro na planilha.")
