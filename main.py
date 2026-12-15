from fastapi import Depends, FastAPI, HTTPException
from sqlalchemy import select
from sqlalchemy.orm import Session

from database import Base, engine, get_session
from models import Tarefas, User
from schemas import AtualizarTarefa, CriarTarefa, EditarTarefa, Tarefa

# ----------------------------------------------------------------------
# Preparação
# ----------------------------------------------------------------------
Base.metadata.create_all(engine)  # cria as tabelas que ainda não existem

# PROVISÓRIO: até existir login, toda tarefa pertence a este usuário de teste.
ID_USUARIO_PROVISORIO = 1


def garantir_usuario_provisorio():
    with Session(engine) as session:
        if session.get(User, ID_USUARIO_PROVISORIO) is None:
            session.add(
                User(
                    id=ID_USUARIO_PROVISORIO,
                    nome_usuario="usuario_teste",
                    senha_hash="provisorio",
                    email="teste@exemplo.com",
                )
            )
            session.commit()


garantir_usuario_provisorio()


def buscar_tarefa_ou_404(session: Session, id_tarefa: int) -> Tarefas:
    tarefa = session.get(Tarefas, id_tarefa)
    if tarefa is None:
        raise HTTPException(status_code=404, detail="Tarefa Não Encontrada")
    return tarefa



# Rotas

app = FastAPI()


@app.get("/")
def pagina_inicial():
    return "Olá mundo"


@app.post("/tarefas", status_code=201, response_model=Tarefa)
def criar_tarefa(dados: CriarTarefa, session: Session = Depends(get_session)):
    tarefa = Tarefas(**dados.model_dump(), id_usuario=ID_USUARIO_PROVISORIO)
    session.add(tarefa)
    session.commit()
    session.refresh(tarefa)  # recarrega os campos gerados pelo banco (id, data)
    return tarefa


@app.get("/tarefas", response_model=list[Tarefa])
def ver_tarefas(session: Session = Depends(get_session)):
    return session.scalars(select(Tarefas)).all()


@app.get("/tarefas/{id_tarefa}", response_model=Tarefa)
def ver_tarefa(id_tarefa: int, session: Session = Depends(get_session)):
    return buscar_tarefa_ou_404(session, id_tarefa)


@app.patch("/tarefas/{id_tarefa}/concluida", response_model=Tarefa)
def tarefa_concluida(
    id_tarefa: int, dados: AtualizarTarefa, session: Session = Depends(get_session)
):
    tarefa = buscar_tarefa_ou_404(session, id_tarefa)
    tarefa.concluida = dados.concluida
    session.commit()
    session.refresh(tarefa)
    return tarefa


@app.patch("/tarefas/{id_tarefa}", response_model=Tarefa)
def atualizar_tarefa(
    id_tarefa: int, dados: EditarTarefa, session: Session = Depends(get_session)
):
    tarefa = buscar_tarefa_ou_404(session, id_tarefa)
    for campo, valor in dados.model_dump(exclude_unset=True).items():
        setattr(tarefa, campo, valor)
    session.commit()
    session.refresh(tarefa)
    return tarefa


@app.delete("/tarefas/{id_tarefa}", status_code=204)
def excluir_tarefa(id_tarefa: int, session: Session = Depends(get_session)):
    tarefa = buscar_tarefa_ou_404(session, id_tarefa)
    session.delete(tarefa)
    session.commit()