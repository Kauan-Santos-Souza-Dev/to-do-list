# Todo List API

API RESTful para gerenciar tarefas, feita com **FastAPI** e **SQLite**. Projeto de estudo baseado no desafio [Todo List API](https://roadmap.sh/projects/todo-list-api) do roadmap.sh.

> **Status:** em desenvolvimento. O CRUD de tarefas funciona e os dados ficam salvos em banco de dados. Cadastro, login e autorização por usuário ainda não foram implementados.

## Tecnologias

- Python
- [FastAPI](https://fastapi.tiangolo.com/)
- [SQLAlchemy](https://www.sqlalchemy.org/) (ORM) com SQLite
- [Pydantic](https://docs.pydantic.dev/) (validação dos dados)
- Uvicorn (servidor)

## Como rodar

1. Clone o repositório e entre na pasta do projeto.

2. Crie e ative um ambiente virtual:

   ```bash
   python -m venv venv
   source venv/bin/activate      # Linux/macOS
   venv\Scripts\activate         # Windows
   ```

3. Instale as dependências:

   ```bash
   pip install -r requirements.txt
   ```

4. Inicie o servidor:

   ```bash
   uvicorn main:app --reload
   ```

5. Acesse:
   - API: http://127.0.0.1:8000
   - Documentação interativa (para testar as rotas): http://127.0.0.1:8000/docs

O arquivo do banco (`dados.db`) é criado automaticamente na primeira execução.

## Estrutura do projeto

| Arquivo | Responsabilidade |
|---|---|
| `main.py` | Rotas da API e preparação inicial (criação das tabelas) |
| `database.py` | Conexão com o banco (engine), classe base e sessão |
| `models.py` | Tabelas do banco (SQLAlchemy): `User` e `Tarefas` |
| `schemas.py` | Modelos de entrada e saída da API (Pydantic) |

## Endpoints

| Ação | Requisição | Sucesso | Erros |
|---|---|---|---|
| Criar tarefa | `POST /tarefas` | 201 | 422 |
| Listar todas as tarefas | `GET /tarefas` | 200 | - |
| Buscar uma tarefa | `GET /tarefas/{id_tarefa}` | 200 | 404 |
| Editar campos da tarefa | `PATCH /tarefas/{id_tarefa}` | 200 | 404, 422 |
| Marcar como concluída | `PATCH /tarefas/{id_tarefa}/concluida` | 200 | 404, 422 |
| Excluir tarefa | `DELETE /tarefas/{id_tarefa}` | 204 | 404 |

### Exemplos de corpo (JSON)

**Criar tarefa** (`POST /tarefas`):

```json
{
  "nome": "Estudar FastAPI",
  "descricao": "Terminar o CRUD da Todo List API",
  "prazo": "2026-12-20"
}
```

**Editar campos** (`PATCH /tarefas/{id_tarefa}`): envie apenas o que quer mudar.

```json
{
  "nome": "Estudar FastAPI e SQLAlchemy"
}
```

**Marcar como concluída** (`PATCH /tarefas/{id_tarefa}/concluida`):

```json
{
  "concluida": true
}
```

### Regras dos dados

- `nome`: texto de até 50 caracteres.
- `descricao`: texto de até 500 caracteres.
- `prazo`: data no formato `AAAA-MM-DD`.
- `id_tarefa`, `concluida` (começa como `false`) e `data_criacao` são definidos pelo sistema.
- Nenhum campo aceita valor nulo.
- A exclusão é **definitiva**: a tarefa apagada não pode ser recuperada.

## Banco de dados

Duas tabelas, com a relação de **um usuário para várias tarefas**:

- `Usuario`: `id`, `nome_usuario`, `senha_hash`, `email` (único).
- `tarefas`: `id_tarefa`, `nome`, `descricao`, `data_criacao`, `prazo`, `concluida` e `id_usuario` (chave estrangeira para `Usuario.id`).

A senha será guardada apenas como **hash**, nunca em texto puro.

> O `create_all` só cria o que falta e não altera tabelas existentes. Se a estrutura das tabelas mudar durante o desenvolvimento, apague o `dados.db` para recriar o banco (isso apaga os dados).

## Limitações conhecidas

- Ainda não há cadastro nem login. Toda tarefa pertence a um usuário de teste (`id = 1`), criado automaticamente na partida.
- Enviar `null` na edição de uma tarefa retorna erro **500**: o banco recusa o valor, mas a API ainda não responde com 422.
- Não há paginação nem filtros na listagem.

## Próximos passos

- [x] Banco de dados
- [ ] Cadastro e login de usuários (com token)
- [ ] Cada usuário acessa apenas as próprias tarefas
- [ ] Paginação e filtros
- [ ] Testes automatizados
- [ ] Extras: ordenação, limite de requisições e refresh token
 