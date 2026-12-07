# Todo List API

API REST de lista de tarefas construída com **FastAPI**. O projeto faz parte de um estudo de desenvolvimento back-end e é desenvolvido por etapas: planejamento, ambiente, construção.

**Versão:** 0.1 (em desenvolvimento)
**Documentação interativa:** `http://127.0.0.1:8000/docs` (gerada automaticamente pelo FastAPI)

---

## Sumário

1. [Visão geral](#1-visão-geral)
2. [Requisitos](#2-requisitos)
3. [Instalação e execução](#3-instalação-e-execução)
4. [Estrutura do projeto](#4-estrutura-do-projeto)
5. [Modelos de dados](#5-modelos-de-dados)
6. [Referência da API](#6-referência-da-api)
7. [Códigos de status e erros](#7-códigos-de-status-e-erros)
8. [Decisões de projeto e limitações](#8-decisões-de-projeto-e-limitações)
9. [Roadmap](#9-roadmap)

---

## 1. Visão geral

O sistema trabalha com dois recursos: **usuários** e **tarefas**. Cada tarefa pertence a um usuário.

Estado atual da versão 0.1:

| Funcionalidade | Situação |
|---|---|
| Criar tarefa | Implementada |
| Listar tarefas | Implementada |
| Buscar tarefa por id | Implementada |
| Marcar tarefa como concluída | Planejada |
| Cadastro e login de usuários | Planejada |
| Persistência em banco de dados | Planejada |

> Nesta versão, as tarefas ficam guardadas **em memória**. Ao reiniciar o servidor, todos os dados são perdidos (ver [seção 8](#8-decisões-de-projeto-e-limitações)).

## 2. Requisitos

- Python 3 (desenvolvido e testado com Python 3.14)
- `pip`
- Windows 11 (ambiente de desenvolvimento). Os comandos abaixo usam o PowerShell.

Dependências principais (lista completa e versões em `requirements.txt`):

| Pacote | Função |
|---|---|
| `fastapi[standard]` | Framework da API. O grupo `[standard]` inclui o servidor Uvicorn e a ferramenta de linha de comando `fastapi` |
| `uvicorn` | Servidor que recebe as requisições e as entrega ao FastAPI |
| `pydantic` | Definição e validação dos modelos de dados |

## 3. Instalação e execução

**1. Clonar o repositório**

```powershell
git clone <url-do-repositório>
cd <pasta-do-projeto>
```

**2. Criar e ativar o ambiente virtual**

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
```

Quando o ambiente está ativo, o terminal mostra `(.venv)` no início da linha.

**3. Instalar as dependências**

```powershell
pip install -r requirements.txt
```

**4. Iniciar o servidor em modo de desenvolvimento**

```powershell
fastapi dev
```

O servidor sobe em `http://127.0.0.1:8000` e reinicia automaticamente quando o código é salvo.

**5. Verificar**

Abra `http://127.0.0.1:8000/docs`. A página lista todas as rotas e permite testá-las pelo navegador (*Try it out* → *Execute*).

## 4. Estrutura do projeto

```
.
├── main.py            # Aplicação FastAPI: modelos, armazenamento e rotas
├── requirements.txt   # Dependências e versões
├── .gitignore         # Arquivos ignorados pelo Git (.venv, __pycache__)
└── README.md          # Esta documentação
```

## 5. Modelos de dados

### 5.1 `CriarTarefa` (entrada)

Dados que o **cliente** envia ao criar uma tarefa.

| Campo | Tipo | Regras |
|---|---|---|
| `nome` | string | Obrigatório. Máximo de 50 caracteres |
| `descricao` | string | Obrigatório. Máximo de 500 caracteres |
| `prazo` | date | Obrigatório. Formato `AAAA-MM-DD` |

### 5.2 `Tarefa` (saída)

Tarefa completa, devolvida pela API. Herda os três campos de `CriarTarefa` e acrescenta quatro campos **definidos pelo servidor**. O cliente não consegue enviá-los.

| Campo | Tipo | Origem |
|---|---|---|
| `nome` | string | Cliente |
| `descricao` | string | Cliente |
| `prazo` | date | Cliente |
| `id_tarefa` | integer | Servidor. Contador sequencial, começa em 1 e nunca é reaproveitado |
| `id_usuario` | integer | Servidor. Nesta versão, valor fixo `0` (será definido pelo login) |
| `concluida` | boolean | Servidor. Sempre `false` na criação |
| `data_criacao` | datetime | Servidor. Data e hora do momento da criação |

> **Por que dois modelos?** Separar o que entra do que sai impede que o cliente defina campos sensíveis, como o `id` e o dono da tarefa. O servidor nunca confia em dados enviados pelo cliente para esses campos.

## 6. Referência da API

### 6.1 Criar tarefa

```
POST /tarefas
```

Cria uma tarefa e a guarda no armazenamento.

**Corpo da requisição** (`application/json`)

```json
{
  "nome": "Lavar louça",
  "descricao": "Fazer isso hoje",
  "prazo": "2026-12-06"
}
```

**Resposta de sucesso:** `200 OK` (ver [seção 9](#9-roadmap): a mudança para `201 Created` está planejada)

```json
{
  "nome": "Lavar louça",
  "descricao": "Fazer isso hoje",
  "prazo": "2026-12-06",
  "id_tarefa": 1,
  "id_usuario": 0,
  "concluida": false,
  "data_criacao": "2026-12-06T20:21:41.398963"
}
```

**Erros**

| Status | Quando |
|---|---|
| `422` | Corpo inválido: campo ausente, `prazo` fora do formato de data, `nome` com mais de 50 caracteres ou `descricao` com mais de 500 |

---

### 6.2 Listar tarefas

```
GET /tarefas
```

Devolve todas as tarefas guardadas, em uma lista. Se não houver nenhuma, devolve uma lista vazia (`[]`), que **não é um erro**.

**Resposta de sucesso:** `200 OK`

```json
[
  {
    "nome": "Lavar louça",
    "descricao": "Agora",
    "prazo": "2026-12-06",
    "id_tarefa": 1,
    "id_usuario": 0,
    "concluida": false,
    "data_criacao": "2026-12-06T20:47:50.357044"
  },
  {
    "nome": "Lavar louça",
    "descricao": "Agora",
    "prazo": "2026-12-06",
    "id_tarefa": 2,
    "id_usuario": 0,
    "concluida": false,
    "data_criacao": "2026-12-06T20:48:04.664323"
  }
]
```

---

### 6.3 Buscar tarefa por id

```
GET /tarefas/{id_tarefa}
```

Devolve uma tarefa específica.

**Parâmetros de caminho**

| Nome | Tipo | Descrição |
|---|---|---|
| `id_tarefa` | integer | Identificador da tarefa |

**Exemplo:** `GET /tarefas/2`

**Resposta de sucesso:** `200 OK`, com o objeto `Tarefa` correspondente.

**Erros**

| Status | Quando | Corpo |
|---|---|---|
| `404` | Não existe tarefa com o id informado | `{"detail": "Tarefa Não Encontrada"}` |
| `422` | O id não é um número inteiro (por exemplo, `/tarefas/abc`) | Detalhes da validação |

---

### 6.4 Rota de teste

```
GET /
```

Rota mínima usada para verificar que o servidor está de pé. Devolve o texto `"Olá mundo"`.

## 7. Códigos de status e erros

| Status | Significado | Onde aparece |
|---|---|---|
| `200` | Deu certo | Todas as rotas atuais |
| `404` | O recurso pedido não existe | `GET /tarefas/{id_tarefa}` |
| `422` | Os dados enviados não passaram na validação | `POST /tarefas`, `GET /tarefas/{id_tarefa}` |

Os erros seguem o formato padrão do FastAPI, com a chave `detail`:

```json
{
  "detail": "Tarefa Não Encontrada"
}
```

## 8. Decisões de projeto e limitações

- **Armazenamento em memória.** As tarefas ficam num dicionário (`id_tarefa` → `Tarefa`) em uma variável global. É uma solução provisória para estudar o fluxo da API. Os dados são perdidos quando o servidor reinicia, o que inclui qualquer salvamento de arquivo em modo `fastapi dev`.
- **Geração de ids por contador.** Um contador global só cresce. Assim, o id de uma tarefa nunca é reaproveitado, mesmo que tarefas sejam removidas no futuro. Usar o tamanho do dicionário como base causaria colisão de ids após uma exclusão.
- **Valores gerados a cada requisição.** `data_criacao` e `id_tarefa` são calculados dentro da função da rota. Valores definidos no corpo de uma classe são avaliados uma única vez, quando o servidor inicia.
- **Sem autenticação nesta versão.** Qualquer cliente pode criar e ler tarefas, e todas pertencem ao usuário `0`.
- **Sem concorrência segura.** O contador global não é protegido contra acessos simultâneos. Isso será resolvido com o banco de dados.

## 9. Roadmap

- [ ] `PATCH /tarefas/{id_tarefa}`: marcar a tarefa como concluída (altera apenas o campo `concluida`)
- [ ] Responder `201 Created` no `POST /tarefas`
- [ ] Documentar o `404` na rota de busca (hoje aparece como "Undocumented" no `/docs`)
- [ ] Cadastro e login de usuários
- [ ] Regra de autorização: cada usuário acessa apenas as próprias tarefas
- [ ] Persistência em banco de dados
- [ ] Demais endpoints definidos no planejamento