# Cadastro de Alunos em Python

Sistema de cadastro de alunos que roda no terminal, feito para praticar os fundamentos de Python: listas, dicionários, funções, loops, condicionais e tratamento de erros.

## Funcionalidades

- Adicionar, listar, buscar, editar e remover alunos (nome, idade e nota)
- Calcular a média geral das notas
- Validar as entradas: nome obrigatório, idade maior que zero e nota entre 0 e 10 (aceita `7,5` ou `7.5`)

## Duas versões

| Arquivo | Onde os dados ficam |
|---|---|
| `cadastro_alunos.py` | Numa lista, na memória. Os dados somem quando o programa é fechado. |
| `cadastro_alunos_sqlite.py` | Num banco de dados SQLite (`escola.db`). Os dados continuam salvos entre uma execução e outra. Cada aluno tem um ID único, então editar e remover funcionam mesmo com nomes repetidos. |

## Como executar

Requer Python 3. Não é preciso instalar bibliotecas: o `sqlite3` já vem com o Python.

```bash
python cadastro_alunos.py
python cadastro_alunos_sqlite.py
```

Na versão SQLite, o arquivo `escola.db` é criado automaticamente na primeira execução.

## Próximos passos

- Interface web com Streamlit
