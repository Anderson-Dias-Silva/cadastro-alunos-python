# 📚 Projeto: Sistema de Cadastro de Alunos
# Você foi contratado para desenvolver um pequeno sistema de cadastro de alunos para uma escola fictícia. O sistema será usado no terminal e deve permitir que o usuário cadastre, consulte e remova alunos, além de exibir informações úteis sobre os dados inseridos.
# 🎯 Objetivo:
# Criar um sistema simples e funcional que utilize tudo o que você aprendeu até agora em Python — como listas, dicionários, funções, loops e condicionais.
# 🧠 O que seu programa deve fazer:
# Exibir um menu com as opções:
# 1. Adicionar aluno
# 2. Listar todos os alunos
# 3. Buscar aluno pelo nome
# 4. Editar aluno
# 5. Remover aluno
# 6. Mostrar média geral das notas
# 7. Sair
# ✏️ Funcionalidades detalhadas:
# ➕ Adicionar aluno
# Pedir o nome, a idade e a nota (0 a 10) do aluno.
# Salvar os dados em um dicionário.
# Adicionar o dicionário a uma lista de alunos.
# 📋 Listar todos os alunos
# Mostrar todos os alunos cadastrados com nome, idade e nota.
# Exibir mensagem se não houver nenhum aluno.
# 🔍 Buscar aluno pelo nome
# Perguntar um nome e procurar na lista.
# Exibir os dados se o aluno for encontrado.
# Se não existir, exibir uma mensagem de erro.
# ✏️ Editar aluno
# Perguntar o nome do aluno e mostrar os dados atuais.
# Pedir os novos valores (Enter em branco mantém o valor atual).
# Validar os novos valores com as mesmas regras do cadastro.
# 🗑️ Remover aluno
# Perguntar o nome do aluno.
# Se existir, remover da lista.
# Se não existir, exibir aviso.
# 📊 Média geral das notas
# Calcular e exibir a média de todas as notas dos alunos cadastrados.
# Se não houver alunos, exibir uma mensagem adequada.
# ✅ Requisitos técnicos:
# Usar listas e dicionários para armazenar os dados.
# Separar funcionalidades em funções.
# Usar um loop principal com menu (while True) para manter o programa rodando até o usuário sair.
# Validar entradas (por exemplo: nota deve ser um número entre 0 e 10).

# ----------------------------------------------------

alunos = []

# ---------- Leitura e validação dos dados ----------
# Estas funções são usadas tanto para ADICIONAR quanto para EDITAR.
# Ao adicionar, chamamos sem argumento: o campo é obrigatório.
# Ao editar, passamos o valor 'atual': se o usuário só apertar Enter, ele é mantido.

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

# ---------- Funções do menu ----------

def adicionar_aluno():
    nome = pedir_nome()
    idade = pedir_idade()
    nota = pedir_nota()

    aluno = {'nome': nome, 'idade': idade, 'nota': nota}
    alunos.append(aluno)
    print(f"Aluno {nome} cadastrado com sucesso!")

def listar_alunos():
    if not alunos:
        print("Sem alunos")
        return
    for aluno in alunos:
        print(f"Nome: {aluno['nome']}, Idade: {aluno['idade']}, Nota: {aluno['nota']}")

def buscar_aluno():
    nome_busca = input('Digite o nome do aluno: ').strip().lower()
    for aluno in alunos:
        if aluno['nome'].strip().lower() == nome_busca:
            print(f"Nome: {aluno['nome']}, Idade: {aluno['idade']}, Nota: {aluno['nota']}")
            return
    print("Aluno não encontrado.")

def editar_aluno():
    nome_editar = input('Digite o nome do aluno que deseja editar: ').strip().lower()
    for aluno in alunos:
        if aluno['nome'].strip().lower() == nome_editar:
            print(f"Dados atuais -> Nome: {aluno['nome']}, Idade: {aluno['idade']}, Nota: {aluno['nota']}")
            print("Digite o novo valor ou apenas Enter para manter o atual (entre colchetes).")
            # 'aluno' aponta para o MESMO dicionário que está dentro da lista,
            # então alterar aqui já altera a lista. Não é preciso remover e adicionar de novo.
            aluno['nome'] = pedir_nome(aluno['nome'])
            aluno['idade'] = pedir_idade(aluno['idade'])
            aluno['nota'] = pedir_nota(aluno['nota'])
            print(f"Aluno {aluno['nome']} atualizado com sucesso!")
            return
    print("Aluno não encontrado.")

def remover_aluno():
    nome_remover = input('Digite o nome do aluno: ').strip().lower()
    for aluno in alunos:
        if aluno['nome'].strip().lower() == nome_remover:
            alunos.remove(aluno)    
            print(f"Aluno {aluno['nome']} removido.")
            return        
    print("Aluno não encontrado.")
    
def media_geral():
    if not alunos:
        print("Nenhum aluno cadastrado.")
        return
    soma = 0
    for aluno in alunos:
        soma += aluno['nota']
    media = soma / len(alunos)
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
        print("Saindo...")
        break
    else:
        print("Opção inválida!")

    input("\nPressione Enter para continuar...")