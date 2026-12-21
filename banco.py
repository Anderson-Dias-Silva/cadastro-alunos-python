# 🗄️ Camada de DADOS: tudo o que conversa com o banco SQLite fica aqui.
#
# Este arquivo não tem input(), print() nem nada de tela. Ele só recebe valores,
# grava ou lê no banco, e devolve o resultado. Quem cuida da tela é o app.py.
#
# Usa o mesmo escola.db do cadastro_alunos_sqlite.py: o que você cadastrar
# no terminal aparece no site, e vice-versa.

import sqlite3
from pathlib import Path

ARQUIVO_BANCO = Path(__file__).parent / "escola.db"


def executar(sql, parametros=()):
    """Abre o banco, executa um comando, grava, fecha e devolve as linhas encontradas."""
    con = sqlite3.connect(ARQUIVO_BANCO)
    con.row_factory = sqlite3.Row
    try:
        linhas = con.execute(sql, parametros).fetchall()
        con.commit()
        return [dict(linha) for linha in linhas]  # cada linha vira um dicionário
    finally:
        con.close()  # fecha sempre, mesmo se der erro no meio


def criar_tabela():
    executar("""
        CREATE TABLE IF NOT EXISTS alunos (
            id    INTEGER PRIMARY KEY AUTOINCREMENT,
            nome  TEXT    NOT NULL,
            idade INTEGER NOT NULL CHECK (idade > 0),
            nota  REAL    NOT NULL CHECK (nota BETWEEN 0 AND 10)
        )
    """)


def listar():
    return executar("SELECT id, nome, idade, nota FROM alunos ORDER BY nome")


def adicionar(nome, idade, nota):
    executar("INSERT INTO alunos (nome, idade, nota) VALUES (?, ?, ?)", (nome, idade, nota))


def editar(id_aluno, nome, idade, nota):
    executar(
        "UPDATE alunos SET nome = ?, idade = ?, nota = ? WHERE id = ?",
        (nome, idade, nota, id_aluno),
    )


def remover(id_aluno):
    executar("DELETE FROM alunos WHERE id = ?", (id_aluno,))


def media_geral():
    """Devolve a média das notas, ou None se não houver alunos."""
    return executar("SELECT AVG(nota) AS media FROM alunos")[0]["media"]
