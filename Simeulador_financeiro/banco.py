import sqlite3
import os
from datetime import datetime, timedelta
from pathlib import Path

PASTA_DADOS = Path("dados")
os.makedirs(PASTA_DADOS, exist_ok=True)
DB_PATH = PASTA_DADOS / "plataforma.db"

def conectar():
    """Cria a conexão com o arquivo do banco de dados SQLite."""
    return sqlite3.connect(DB_PATH)

def inicializar_banco():
    """Cria as tabelas de usuários e histórico se elas ainda não existirem."""
    conn = conectar()
    cursor = conn.cursor()
    
    # Ativa o suporte a chaves estrangeiras no SQLite
    cursor.execute("PRAGMA foreign_keys = ON;")
    
    # 1. Tabela de Usuários
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS usuarios (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        username TEXT UNIQUE NOT NULL,
        senha TEXT NOT NULL,
        ultima_resposta TEXT
    )
    """)
    
    # 2. NOVA: Tabela de Histórico de Simulações vinculada ao Usuário
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS simulacoes (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        usuario_id INTEGER NOT NULL,
        valor_inicial REAL NOT NULL,
        aporte REAL NOT NULL,
        meses INTEGER NOT NULL,
        taxa_inflacao REAL,
        data_registro TEXT NOT NULL,
        FOREIGN KEY (usuario_id) REFERENCES usuarios (id) ON DELETE CASCADE
    )
    """)
    
    conn.commit()
    conn.close()

def db_cadastrar_usuario(username, password):
    """Insere um novo usuário no banco de dados com segurança."""
    try:
        conn = conectar()
        cursor = conn.cursor()
        cursor.execute("INSERT INTO usuarios (username, senha) VALUES (?, ?)", (username, password))
        conn.commit()
        conn.close()
        return True
    except sqlite3.IntegrityError:
        return False

def db_verificar_trava(username):
    """Verifica no banco se o usuário está liberado (True) ou travado (False)."""
    conn = conectar()
    cursor = conn.cursor()
    cursor.execute("SELECT ultima_resposta FROM usuarios WHERE username = ?", (username,))
    resultado = cursor.fetchone()
    conn.close()
    
    if not resultado:
        return False, "Usuário não encontrado."
        
    ultima_data_str = resultado[0]
    
    if not ultima_data_str:
        return True, 0
        
    ultima_data = datetime.fromisoformat(ultima_data_str)
    proxima_liberacao = ultima_data + timedelta(days=7)
    agora = datetime.now()
    
    if agora >= proxima_liberacao:
        return True, 0
        
    tempo_restante = proxima_liberacao - agora
    return False, tempo_restante.days

def db_registrar_resposta(username):
    """Grava o carimbo de data/hora atual na conta do usuário no banco."""
    conn = conectar()
    cursor = conn.cursor()
    agora_str = datetime.now().isoformat()
    cursor.execute("UPDATE usuarios SET ultima_resposta = ? WHERE username = ?", (agora_str, username))
    conn.commit()
    conn.close()

# --- NOVAS FUNÇÕES DO HISTÓRICO LINKADO ---

def db_salvar_simulacao(username, valor_inicial, aporte, meses, taxa_inflacao):
    """Busca o ID do usuário e salva a simulação atrelada a ele."""
    conn = conectar()
    cursor = conn.cursor()
    
    # Busca o ID correspondente ao nome do usuário
    cursor.execute("SELECT id FROM usuarios WHERE username = ?", (username,))
    user_row = cursor.fetchone()
    
    if not user_row:
        conn.close()
        return False
        
    usuario_id = user_row[0]
    agora_str = datetime.now().strftime('%d/%m/%Y %H:%M:%S')
    
    # Insere os dados na tabela de simulações com o ID correto
    cursor.execute("""
        INSERT INTO simulacoes (usuario_id, valor_inicial, aporte, meses, taxa_inflacao, data_registro)
        VALUES (?, ?, ?, ?, ?, ?)
    """, (usuario_id, valor_inicial, aporte, meses, taxa_inflacao, agora_str))
    
    conn.commit()
    conn.close()
    return True

def db_buscar_historico_usuario(username):
    """Busca todas as simulações já salvas por um usuário específico."""
    conn = conectar()
    cursor = conn.cursor()
    
    cursor.execute("""
        SELECT s.valor_inicial, s.aporte, s.meses, s.taxa_inflacao, s.data_registro 
        FROM simulacoes s
        JOIN usuarios u ON s.usuario_id = u.id
        WHERE u.username = ?
        ORDER BY s.id DESC
    """, (username,))
    
    rows = cursor.fetchall()
    conn.close()
    
    # Formata como lista de dicionários para a API enviar como JSON de forma limpa
    historico = []
    for r in rows:
        historico.append({
            "valor_inicial": r[0],
            "aporte": r[1],
            "meses": r[2],
            "taxa_inflacao": r[3],
            "data_registro": r[4]
        })
    return historico
