# Todo List API
 
API RESTful para gerenciar tarefas, feita com **FastAPI**. Projeto de estudo baseado no desafio [Todo List API](https://roadmap.sh/projects/todo-list-api) do roadmap.sh.
 
> **Status:** em desenvolvimento. O CRUD de tarefas funciona, mas os dados ficam **em memória** e somem quando o servidor reinicia. Banco de dados, cadastro, login e autorização ainda não foram implementados.
 
## Tecnologias
 
- Python
- [FastAPI](https://fastapi.tiangolo.com/)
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
   pip install fastapi uvicorn
   ```
 
4. Inicie o servidor:
 
   ```bash
   uvicorn main:app --reload
   ```
 
5. Acesse:
   - API: http://127.0.0.1:8000
   - Documentação interativa (para testar as rotas): http://127.0.0.1:8000/docs
 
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
  "nome": "Estudar FastAPI e Pydantic"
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
- A exclusão é **definitiva**: a tarefa apagada não pode ser recuperada.
 
## Limitações conhecidas
 
- Os dados ficam em um dicionário na memória e são perdidos ao reiniciar o servidor.
- Ainda não há usuários: o campo `id_usuario` está fixo em `0`.
- A edição aceita `null` nos campos, o que permite apagar `nome`, `descricao` e `prazo`.
 
## Próximos passos
 
- [ ] Banco de dados
- [ ] Cadastro e login de usuários (com token)
- [ ] Cada usuário acessa apenas as próprias tarefas
- [ ] Paginação e filtros
- [ ] Testes automatizados
- [ ] Extras: ordenação, limite de requisições e refresh token
 