# Código quase 100% escrito a mão 

from datetime import date, datetime

from fastapi import FastAPI, HTTPException # Trazer o FastAPI
from pydantic import BaseModel, Field

tarefas = {}
contador = 0    

# Modelo de uma tarefa a ser criada - Os dados vem do usuário
class CriarTarefa(BaseModel):
    nome: str = Field(max_length=50)
    descricao: str = Field(max_length=500)
    prazo: date


# Criar a tarefa completa - Os campos são definidos pelo sistema.
class Tarefa(CriarTarefa):
    id_tarefa: int
    id_usuario: int
    concluida: bool
    data_criacao: datetime

# Criar uma classe para atualizar Tarefa 
class AtualizarTarefa(BaseModel):
    concluida: bool

# Criar uma classe para editar uma tarefa
class EditarTarefa(BaseModel):
    nome: str | None = Field(default = None, max_length=50) 
    descricao: str | None = Field(default = None, max_length=500) 
    prazo: date | None = None

app = FastAPI() # Criar um app

# Rota para enviar uma tarefa completa
@app.post("/tarefas", status_code=201) # Método + endereço
def criar_tarefas(tarefa: CriarTarefa):
    global contador
    contador += 1

    id_tarefa = contador           
    id_usuario = 0                 
    concluida = False              
    data_criacao = datetime.now()  

    tarefa_completa = Tarefa(nome = tarefa.nome ,prazo = tarefa.prazo, descricao = tarefa.descricao , id_tarefa = id_tarefa , id_usuario = id_usuario, concluida= concluida , data_criacao= data_criacao)
    # Para cada tarefa adiciona o ID da tarefa no dicionário tarefas - ID como chave e tarefa_completa como valor
    tarefas[id_tarefa] = tarefa_completa
    return tarefa_completa

# Rota para atualizar o campo concluida de uma tarefa
@app.patch("/tarefas/{id_tarefa}/concluida")
def tarefa_concluida(id_tarefa: int, dados: AtualizarTarefa):
    # Se a tarefa existir
    if id_tarefa in tarefas:
        # Atualiza o campo concluida da tarefa com o valor enviado pelo usuário
        tarefas[id_tarefa].concluida = dados.concluida
        return tarefas[id_tarefa]
    else:
        raise HTTPException(status_code=404, detail="Tarefa Não Encontrada")
        
# Página inicial
@app.get("/") 
def pagina_inicial():
    return "Olá mundo"

# Rota para visualizar TODAS as tarefas
@app.get("/tarefas") 
def ver_tarefas():
    valores_tarefas = tarefas.values()
    lista_valores = list(valores_tarefas)
    return lista_valores

# Rota para visualizar tarefas ESPECÍFICAS
@app.get("/tarefas/{id_tarefa}") 
def ver_tarefa(id_tarefa : int):
    if id_tarefa in tarefas:
        return tarefas[id_tarefa]
    else: 
        raise HTTPException(status_code=404, detail="Tarefa Não Encontrada")

# Rota para excluir uma tarefa
@app.delete("/tarefas/{id_tarefa}", status_code=204) 
def excluir_tarefa(id_tarefa: int):
    if id_tarefa in tarefas:
        # Excluir a tarefa
        del tarefas[id_tarefa]
    else:
        raise HTTPException(status_code=404, detail="Tarefa Não Encontrada")

# Rota para alterar os campos enviados pelo usuário de uma tarefa
@app.patch("/tarefas/{id_tarefa}")
def atualizar_tarefa(id_tarefa: int, dados: EditarTarefa):
    # Pega os dados enviados pelo usuário e transforma em um dicionário
    dados_enviados = dados.model_dump(exclude_unset=True)
    # Se a tarefa existir
    if id_tarefa in tarefas:
        # Atualiza os campos da tarefa com os valores enviados pelo usuário
        for campo, valor in dados_enviados.items():
            setattr(tarefas[id_tarefa], campo, valor)
        return tarefas[id_tarefa]
    else:
        raise HTTPException(status_code=404, detail="Tarefa Não Encontrada")