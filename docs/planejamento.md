# Todo List API: Planejamento

Documento de planejamento do projeto **Todo List API** ([roadmap.sh](https://roadmap.sh/projects/todo-list-api)), construído com **FastAPI**. Reúne as decisões, o modelo de dados, os endpoints e as regras de negócio definidas antes de programar.

## Sumário

1. [Visão geral](#1-visão-geral)
2. [Decisões tomadas](#2-decisões-tomadas)
3. [Glossário](#3-glossário)
4. [Recursos e campos](#4-recursos-e-campos)
5. [Relacionamento entre os recursos](#5-relacionamento-entre-os-recursos)
6. [Endpoints](#6-endpoints)
7. [O que a pessoa envia e o que o sistema define](#7-o-que-a-pessoa-envia-e-o-que-o-sistema-define)
8. [Regra de autorização](#8-regra-de-autorização)

---

## 1. Visão geral

Uma **API RESTful** que permite a usuários:

- criar uma conta e fazer login (recebendo um **token**);
- criar, listar, atualizar e excluir **as próprias tarefas**;
- ser impedidos de acessar ou modificar tarefas de outras pessoas.

A API não tem interface gráfica. Outros programas (site, aplicativo) conversam com ela por requisições HTTP, trocando dados em formato **JSON**.

## 2. Decisões tomadas

| Decisão | Escolha | Motivo |
| --- | --- | --- |
| Framework | **FastAPI** | Menos abstração que o Django REST Framework, o que permite entender cada peça |
| Banco de dados (inicial) | SQLite | Não exige instalação; permite focar na lógica |
| ORM | SQLAlchemy | Mais usado no ecossistema FastAPI |
| Validação | Pydantic | Já integrado ao FastAPI |
| Testes | pytest | Padrão do ecossistema Python |
| Escopo | Apenas **usuários e tarefas** | Sem "listas" agrupando tarefas, para focar nos conceitos de back-end |
| Nome do recurso | **Tarefa** (*task*) | "Afazer" e "tarefa" eram sinônimos; usar dois nomes gera confusão no código |

## 3. Glossário

| Termo | Significado |
| --- | --- |
| **Recurso** | Uma "coisa" que existe no sistema (usuário, tarefa). |
| **Campo / atributo** | Cada informação que um recurso guarda. |
| **Endpoint** | Combinação de método HTTP + caminho que representa uma ação possível na API. |
| **Método HTTP** | O "verbo" da requisição: `GET`, `POST`, `PATCH`, `PUT`, `DELETE`. |
| **Caminho (path)** | O "endereço" do recurso. Ex.: `/tarefas/7`. Diz **qual** recurso. |
| **Query string** | Parte após `?` no endereço. Informações **opcionais** (filtro, paginação). Ex.: `/tarefas?concluida=true`. |
| **Corpo (body)** | Dados enviados dentro da requisição, em JSON. |
| **Cabeçalho (header)** | Informações sobre a requisição. O token irá aqui. |
| **JSON** | Formato de texto com pares `"campo": valor`. |
| **Chave primária (id)** | Identificador único, imutável e nunca reutilizado de um registro. |
| **Chave estrangeira** | Campo que guarda o id de outro registro, ligando duas tabelas. |
| **Unicidade** | Restrição que impede valores repetidos em um campo. |
| **Booleano** | Valor que só admite verdadeiro ou falso. |
| **Autenticação** | Responde "quem é você?". |
| **Autorização** | Responde "você pode fazer isso?". |
| **Token** | Credencial temporária que prova a identidade de quem faz a requisição. |

## 4. Recursos e campos

### Usuário

| Campo | Função | Observações |
| --- | --- | --- |
| `id` | Identidade do usuário | Criado pelo sistema; único; imutável |
| `nome de usuário` | Como a pessoa é chamada | Pode se repetir entre usuários |
| `e-mail` | Contato e login | **Único**, mas pode ser alterado |
| `senha` | Prova de identidade | Nunca guardada em texto puro |

### Tarefa

| Campo | Função | Observações |
| --- | --- | --- |
| `id` | Identidade da tarefa | Auto incremento; criado pelo sistema |
| `nome` | Identificar a tarefa com um nome | Texto enviado pelo usuário; máximo de 50 caracteres |
| `descrição` | O que deve ser feito | Texto enviado pelo usuário; máximo de 500 caracteres |
| `data de criação` | Quando foi criada | Definida pelo sistema |
| `prazo` | Até quando deve ser feita | Informado pela pessoa |
| `concluída` | Se está feita ou pendente | Booleano: `verdadeiro` = concluída, `falso` = pendente; valor padrão: `falso` |
| `id do usuário` | Dono da tarefa | Chave estrangeira para o usuário |

### Por que o id existe

O que **descreve** algo (nome, e-mail, descrição) pode se repetir ou mudar. O que **identifica** algo não pode.

Exemplo: se as tarefas guardassem o **e-mail** do dono e o João trocasse `joao@a.com` por `joao@b.com`, o sistema perderia a ligação com as tarefas dele. O **id** resolve isso, porque nunca muda.

O IP também não serve como identificador: muda quando a pessoa troca de rede e pode ser compartilhado por várias pessoas.

## 5. Relacionamento entre os recursos

```
Usuário (1) ───────< (N) Tarefa
   id                      id
                           id do usuário  ──► aponta para Usuário.id
```

Um usuário possui **várias** tarefas. Cada tarefa pertence a **um** usuário.

## 6. Endpoints

| Ação | Requisição | Corpo (JSON) |
| --- | --- | --- |
| Criar conta | `POST /usuarios` | nome de usuário, e-mail, senha |
| Login | `POST /login` | e-mail, senha |
| Criar tarefa | `POST /tarefas` | nome, descrição, prazo |
| Listar tarefas | `GET /tarefas` | não tem |
| Marcar como concluída | `PATCH /tarefas/{id}` | `{ "concluida": true }` |
| Excluir tarefa | `DELETE /tarefas/{id}` | não tem |

### Observações

- **O id vai no caminho**, e não o nome ou a data. O id é único e imutável; o nome pode se repetir e ser editado.
- **Caminho × query string:** o caminho diz *qual recurso*; a query string diz *como você quer vê-lo*.
- **`PATCH` × `PUT`:** `PATCH` altera só os campos enviados; `PUT` espera o recurso inteiro.
- **Login usa `POST`:** `GET` não leva corpo, e a senha ficaria exposta no endereço. Além disso, o login cria algo novo (o token).
- **Logout:** com token, normalmente o aplicativo apenas descarta o token.

## 7. O que a pessoa envia e o que o sistema define

Regra geral: **a pessoa envia só o que só ela sabe; o que o sistema consegue saber ou deve controlar, o sistema define.**

### Exemplo: `POST /tarefas`

A pessoa envia:

```json
{ "nome": "Estudar", "descricao": "Estudar FastAPI", "prazo": "2026-12-10" }
```

O sistema define sozinho:

| Campo | Motivo |
| --- | --- |
| `id` | Garantia de unicidade |
| `data de criação` | Fato que o sistema conhece; evita datas falsas |
| `concluída` | Valor inicial sempre `falso`; uma tarefa nova ainda não foi feita |
| `id do usuário` | Vem do **token**; se viesse no corpo, alguém poderia criar tarefas no nome de outra pessoa |

## 8. Regra de autorização

> Um usuário não pode modificar nem excluir tarefas de outra pessoa.

**Cenário:** a tarefa 7 pertence ao João. A Maria está logada e envia `DELETE /tarefas/7`.

1. **Autenticação** ("quem é você?"): o token da Maria é válido.
2. **Autorização** ("você pode fazer isso?"): a tarefa 7 não é dela.

**Regra de verificação:**

> Comparar o **id do usuário** guardado na tarefa (chave estrangeira) com o **id de quem faz a requisição** (obtido do token). Se forem iguais, permitir. Se forem diferentes, negar.

**Por que é uma regra delicada:** se o sistema verificar só a autenticação, a API funciona normalmente, mas qualquer usuário logado consegue alterar ou apagar tarefas alheias. É uma falha de segurança que não gera erro visível.

A mesma lógica vale para `GET /tarefas`: cada usuário vê apenas as próprias tarefas.