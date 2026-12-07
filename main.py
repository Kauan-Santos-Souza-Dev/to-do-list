from datetime import date, datetime

from fastapi import FastAPI, HTTPException# Trazer o FastAPI
from pydantic import BaseModel, Field

tarefas = {}
contador = 0    

# Modelo de uma tarefa a ser criada
class CriarTarefa(BaseModel):
    nome: str = Field(max_length=50)
    descricao: str = Field(max_length=500)
    prazo: date


# Criar a tarefa completa
class Tarefa(CriarTarefa):
    id_tarefa: int
    id_usuario: int
    concluida: bool
    data_criacao: datetime

app = FastAPI() # Criar um app 

# Rota
@app.post("/tarefas") # Método + endereço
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

    ##if id_tarefa in tarefas:
    ##    return tarefas[id_tarefa]
    ##else:
        
