# 📚 Projeto: Sistema de Cadastro de Alunos — versão com banco de dados (SQLite)
#
# É o mesmo programa do cadastro_alunos.py, mas agora os dados ficam gravados no
# arquivo escola.db (criado na mesma pasta deste script). Você pode fechar o programa
# e abrir de novo: os alunos continuam lá.
#
# O que mudou em relação à versão com lista:
#   alunos = []                 ->  tabela "alunos" dentro do arquivo escola.db
#   cada dicionário             ->  uma linha da tabela
#   alunos.append(aluno)        ->  INSERT
#   for aluno in alunos: if...  ->  SELECT ... WHERE
#   aluno['nota'] = nova_nota   ->  UPDATE
#   alunos.remove(aluno)        ->  DELETE
#   soma / len(alunos)          ->  SELECT AVG(nota)
#
# Novidade: cada aluno ganha um ID único, gerado pelo próprio banco.
# Com ele, editar e remover funcionam mesmo quando existem dois alunos com o mesmo nome.

import sqlite3
from pathlib import Path

# ---------- Conexão com o banco ----------

# Path(__file__).parent = pasta onde este script está.
# Assim o escola.db fica sempre ao lado do script, de onde quer que você o execute.
ARQUIVO_BANCO = Path(__file__).parent / "escola.db"

con = sqlite3.connect(ARQUIVO_BANCO)   # abre o banco (e cria o arquivo, se ainda não existir)
con.row_factory = sqlite3.Row          # permite ler as colunas pelo nome: aluno['nome']

# O LOWER() do SQLite só converte letras sem acento ("É" continuaria "É").
# Por isso registramos o .lower() do Python como uma função que o SQL pode usar,
# para que a busca por "érica" encontre "Érica".
con.create_function("py_lower", 1, str.lower)

# Cria a tabela apenas na primeira execução (IF NOT EXISTS).
# Os CHECKs repetem as validações do Python: o banco também se protege contra dados inválidos.
con.execute("""
    CREATE TABLE IF NOT EXISTS alunos (
        id    INTEGER PRIMARY KEY AUTOINCREMENT,
        nome  TEXT    NOT NULL,
        idade INTEGER NOT NULL CHECK (idade > 0),
        nota  REAL    NOT NULL CHECK (nota BETWEEN 0 AND 10)
    )
""")
con.commit()

# ---------- Leitura e validação dos dados (iguais à versão com lista) ----------

def pedir_nome(atual=None):
    while True:
        prompt = 'Nome do aluno: ' if atual is None else f'Nome [{atual}]: '
        nome = input(prompt).strip()
        if nome:
            return nome
        if atual is not None:
            return atual
        print("O nome não pode ficar vazio.")

def pedir_idade(atual=None):
    while True:
        prompt = 'Idade: ' if atual is None else f'Idade [{atual}]: '
        texto = input(prompt).strip()
        if not texto and atual is not None:
            return atual
        try:
            idade = int(texto)
            if idade > 0:
                return idade
            print("A idade deve ser maior que zero.")
        except ValueError:
            print("Digite um número inteiro.")

def pedir_nota(atual=None):
    while True:
        prompt = 'Nota (0 a 10): ' if atual is None else f'Nota (0 a 10) [{atual}]: '
        texto = input(prompt).strip()
        if not texto and atual is not None:
            return atual
        try:
            nota = float(texto.replace(',', '.'))  # aceita "7,5" e "7.5"
            if 0 <= nota <= 10:
                return nota
            print("A nota deve estar entre 0 e 10.")
        except ValueError:
            print("Digite um número válido.")

# ---------- Funções auxiliares ----------

def mostrar_aluno(aluno):
    print(f"ID: {aluno['id']}, Nome: {aluno['nome']}, Idade: {aluno['idade']}, Nota: {aluno['nota']}")

def buscar_por_nome(nome):
    # O "?" é preenchido pelo sqlite3 com o valor da tupla, de forma segura.
    # Nunca monte o SQL com f-string usando o que o usuário digitou (risco de SQL injection).
    return con.execute(
        "SELECT id, nome, idade, nota FROM alunos WHERE py_lower(nome) = ?",
        (nome.strip().lower(),),
    ).fetchall()

def selecionar_aluno():
    """Pergunta o nome e devolve UM aluno. Se houver nomes repetidos, pede o ID."""
    encontrados = buscar_por_nome(input('Digite o nome do aluno: '))
    if not encontrados:
        print("Aluno não encontrado.")
        return None
    if len(encontrados) == 1:
        return encontrados[0]

    print("Há mais de um aluno com esse nome:")
    for aluno in encontrados:
        mostrar_aluno(aluno)
    while True:
        try:
            id_escolhido = int(input("Digite o ID do aluno: "))
        except ValueError:
            print("Digite um número inteiro.")
            continue
        for aluno in encontrados:
            if aluno['id'] == id_escolhido:
                return aluno
        print("Esse ID não está na lista acima.")

# ---------- Funções do menu ----------

def adicionar_aluno():
    nome = pedir_nome()
    idade = pedir_idade()
    nota = pedir_nota()

    cursor = con.execute(
        "INSERT INTO alunos (nome, idade, nota) VALUES (?, ?, ?)",
        (nome, idade, nota),
    )
    con.commit()  # grava de fato no arquivo; sem o commit a alteração se perde ao sair
    print(f"Aluno {nome} cadastrado com sucesso! (ID {cursor.lastrowid})")

def listar_alunos():
    alunos = con.execute("SELECT id, nome, idade, nota FROM alunos ORDER BY nome").fetchall()
    if not alunos:
        print("Sem alunos")
        return
    for aluno in alunos:
        mostrar_aluno(aluno)

def buscar_aluno():
    encontrados = buscar_por_nome(input('Digite o nome do aluno: '))
    if not encontrados:
        print("Aluno não encontrado.")
        return
    for aluno in encontrados:
        mostrar_aluno(aluno)

def editar_aluno():
    aluno = selecionar_aluno()
    if aluno is None:
        return

    print("Dados atuais -> ", end="")
    mostrar_aluno(aluno)
    print("Digite o novo valor ou apenas Enter para manter o atual (entre colchetes).")
    nome = pedir_nome(aluno['nome'])
    idade = pedir_idade(aluno['idade'])
    nota = pedir_nota(aluno['nota'])

    con.execute(
        "UPDATE alunos SET nome = ?, idade = ?, nota = ? WHERE id = ?",
        (nome, idade, nota, aluno['id']),
    )
    con.commit()
    print(f"Aluno {nome} atualizado com sucesso!")

def remover_aluno():
    aluno = selecionar_aluno()
    if aluno is None:
        return

    con.execute("DELETE FROM alunos WHERE id = ?", (aluno['id'],))
    con.commit()
    print(f"Aluno {aluno['nome']} removido.")

def media_geral():
    # O próprio banco calcula a média. Se a tabela estiver vazia, AVG devolve NULL (None no Python).
    media = con.execute("SELECT AVG(nota) FROM alunos").fetchone()[0]
    if media is None:
        print("Nenhum aluno cadastrado.")
        return
    print(f"Média geral: {media:.2f}")

def mostrar_menu():
    print("\n1. Adicionar aluno\n2. Listar todos os alunos\n3. Buscar aluno pelo nome\n4. Editar aluno\n5. Remover aluno\n6. Mostrar média geral das notas\n7. Sair")

while True:
    mostrar_menu()
    opcao = input("Escolha: ")
    if opcao == "1":
        adicionar_aluno()
    elif opcao == "2":
        listar_alunos()
    elif opcao == "3":
        buscar_aluno()
    elif opcao == "4":
        editar_aluno()
    elif opcao == "5":
        remover_aluno()
    elif opcao == "6":
        media_geral()
    elif opcao == "7":
        con.close()  # fecha a conexão com o banco antes de sair
        print("Saindo...")
        break
    else:
        print("Opção inválida!")

    input("\nPressione Enter para continuar...")
