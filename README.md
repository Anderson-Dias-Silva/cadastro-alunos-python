# Cadastro de Alunos em Python

Sistema de cadastro de alunos feito para praticar Python, em três etapas: primeiro no terminal com listas e dicionários, depois com banco de dados SQLite e, por fim, com interface web em Streamlit.

## Funcionalidades

- Adicionar, listar, buscar, editar e remover alunos (nome, idade e nota)
- Calcular a média geral das notas
- Validar as entradas: nome obrigatório, idade maior que zero e nota entre 0 e 10

## Três versões

| Versão | Arquivos | Onde os dados ficam |
|---|---|---|
| Terminal com lista | `cadastro_alunos.py` | Na memória. Somem quando o programa é fechado. |
| Terminal com banco | `cadastro_alunos_sqlite.py` | No banco SQLite (`escola.db`). |
| Interface web | `app.py` (tela) e `banco.py` (dados) | No mesmo `escola.db`: o que é cadastrado no terminal aparece no site, e vice-versa. |

O `escola.db` é criado automaticamente na primeira execução.

## Como executar

**Versões de terminal:** requerem apenas o Python 3.

```bash
python cadastro_alunos.py
python cadastro_alunos_sqlite.py
```

**Interface web:** instale o Streamlit uma vez e depois inicie o app.

```bash
python -m pip install -r requirements.txt
python -m streamlit run app.py
```

O navegador abre em `http://localhost:8501`. Para encerrar, use `Ctrl+C` no terminal.

O app não tem login e, por isso, está configurado em `.streamlit/config.toml` para aceitar acessos apenas do próprio computador.
