# 🖥️ Camada de TELA: a interface do cadastro de alunos, feita com Streamlit.
#
# Para abrir, rode no terminal, dentro da pasta projeto:
#     python -m streamlit run app.py
#
# COMO O STREAMLIT FUNCIONA (a ideia mais importante):
# A cada clique, ele executa este arquivo INTEIRO de novo, de cima para baixo, e
# redesenha a tela. Por isso não existe "while True": o próprio Streamlit faz esse papel.
#
# Quando um botão tem on_click=funcao, a ordem é:
#     1. você clica   2. a função roda (ex.: grava no banco)   3. a tela é redesenhada
#
# st.session_state é um dicionário que guarda o que está em cada campo da tela.
# O nome de cada campo nesse dicionário é o "key" que damos a ele.
# Também o usamos para guardar as mensagens de "sucesso" e "erro" até a tela ser redesenhada.

import streamlit as st

import banco

st.set_page_config(page_title="Cadastro de Alunos", page_icon="🎓")
banco.criar_tabela()


# ---------- Funções chamadas pelos botões ----------

def dados_validos(nome, idade, nota):
    """Guarda uma mensagem de erro e devolve False se faltar algum dado."""
    # Os limites (idade mínima 1, nota de 0 a 10) já são garantidos pelos campos da tela.
    if not nome:
        st.session_state["erro"] = "O nome não pode ficar vazio."
        return False
    if idade is None or nota is None:
        st.session_state["erro"] = "Preencha a idade e a nota."
        return False
    return True


def adicionar_aluno():
    nome = st.session_state["novo_nome"].strip()
    idade = st.session_state["nova_idade"]
    nota = st.session_state["nova_nota"]
    if not dados_validos(nome, idade, nota):
        return

    banco.adicionar(nome, idade, nota)
    st.session_state["sucesso"] = f"Aluno {nome} cadastrado com sucesso!"

    # Limpa os campos para o próximo cadastro
    st.session_state["novo_nome"] = ""
    st.session_state["nova_idade"] = None
    st.session_state["nova_nota"] = None


def editar_aluno(id_aluno):
    nome = st.session_state[f"nome_{id_aluno}"].strip()
    idade = st.session_state[f"idade_{id_aluno}"]
    nota = st.session_state[f"nota_{id_aluno}"]
    if not dados_validos(nome, idade, nota):
        return

    banco.editar(id_aluno, nome, idade, nota)
    st.session_state["sucesso"] = f"Aluno {nome} atualizado com sucesso!"


def remover_aluno(aluno):
    banco.remover(aluno["id"])
    st.session_state["sucesso"] = f"Aluno {aluno['nome']} removido."


# ---------- Topo da página ----------

st.title("🎓 Cadastro de Alunos da Escola PYTHON")

alunos = banco.listar()
media = banco.media_geral()

coluna1, coluna2 = st.columns(2)
coluna1.metric("Alunos cadastrados", len(alunos))
coluna2.metric("Média geral", "—" if media is None else f"{media:.2f}".replace(".", ","))

# Lugar fixo das mensagens. O container existe sempre, mesmo vazio: sem ele, a mensagem
# mudaria a posição das abas e o Streamlit voltaria para a primeira aba a cada cadastro.
# O pop() lê a mensagem e já a apaga, para ela sumir na próxima vez que a tela for redesenhada.
with st.container():
    if "sucesso" in st.session_state:
        st.success(st.session_state.pop("sucesso"))
    if "erro" in st.session_state:
        st.error(st.session_state.pop("erro"))

# Dicionário {id: aluno}, usado para escolher um aluno nas abas Editar e Remover
alunos_por_id = {aluno["id"]: aluno for aluno in alunos}


def rotulo(id_aluno):
    """Texto exibido na lista de escolha. O ID diferencia alunos com o mesmo nome."""
    return f"{alunos_por_id[id_aluno]['nome']} (ID {id_aluno})"


# ---------- Abas: cada uma substitui uma opção do menu do terminal ----------

aba_lista, aba_adicionar, aba_editar, aba_remover = st.tabs(
    ["📋 Alunos", "➕ Adicionar", "✏️ Editar", "🗑️ Remover"]
)

with aba_lista:
    busca = st.text_input("Buscar pelo nome", placeholder="Digite o nome ou parte dele")
    encontrados = [a for a in alunos if busca.strip().lower() in a["nome"].lower()]

    if not alunos:
        st.info("Nenhum aluno cadastrado. Use a aba Adicionar para começar.")
    elif not encontrados:
        st.warning("Aluno não encontrado.")
    else:
        st.dataframe(
            encontrados,
            hide_index=True,
            column_config={
                "id": "ID",
                "nome": "Nome",
                "idade": "Idade",
                "nota": st.column_config.NumberColumn("Nota", format="localized"),  # 7,5 em vez de 7.5
            },
        )

with aba_adicionar:
    # Dentro de um st.form, a tela só é atualizada quando o botão é clicado,
    # e não a cada campo preenchido.
    with st.form("form_adicionar"):
        st.text_input("Nome", key="novo_nome")
        st.number_input("Idade", min_value=1, step=1, value=None, key="nova_idade")
        st.number_input("Nota (0 a 10)", min_value=0.0, max_value=10.0, step=0.5, value=None, key="nova_nota")
        st.form_submit_button("Cadastrar", type="primary", on_click=adicionar_aluno)

with aba_editar:
    if not alunos:
        st.info("Nenhum aluno para editar.")
    else:
        id_editar = st.selectbox("Aluno", list(alunos_por_id), format_func=rotulo, key="escolha_editar")
        aluno = alunos_por_id[id_editar]

        with st.form("form_editar"):
            # O ID no key faz cada aluno ter os próprios campos, já preenchidos com os dados atuais
            st.text_input("Nome", value=aluno["nome"], key=f"nome_{id_editar}")
            st.number_input("Idade", min_value=1, step=1, value=aluno["idade"], key=f"idade_{id_editar}")
            st.number_input("Nota (0 a 10)", min_value=0.0, max_value=10.0, step=0.5, value=aluno["nota"], key=f"nota_{id_editar}")
            st.form_submit_button("Salvar alterações", type="primary", on_click=editar_aluno, args=(id_editar,))

with aba_remover:
    if not alunos:
        st.info("Nenhum aluno para remover.")
    else:
        id_remover = st.selectbox("Aluno", list(alunos_por_id), format_func=rotulo, key="escolha_remover")
        confirmado = st.checkbox("Confirmo que quero remover este aluno", key=f"confirmar_{id_remover}")
        # O botão só é liberado depois da confirmação, porque a remoção não tem volta
        st.button("Remover", disabled=not confirmado, on_click=remover_aluno, args=(alunos_por_id[id_remover],))
