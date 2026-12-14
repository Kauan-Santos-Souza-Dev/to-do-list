from datetime import date, datetime

from fastapi import Depends, FastAPI, HTTPException
from pydantic import BaseModel, ConfigDict, Field
from sqlalchemy import ForeignKey, String, create_engine, select
from sqlalchemy.orm import DeclarativeBase, Mapped, Session, mapped_column, relationship


engine = create_engine("sqlite:///dados.db", echo=False)


class Base(DeclarativeBase):
    pass


# Modelos do BANCO (SQLAlchemy): descrevem como a tabela é guardada
class User(Base):
    __tablename__ = "Usuario"

    id: Mapped[int] = mapped_column(primary_key=True)
    nome_usuario: Mapped[str] = mapped_column(String(50))
    senha_hash: Mapped[str] = mapped_column(String(255))
    email: Mapped[str] = mapped_column(String(254), unique=True)

    tarefas: Mapped[list["Tarefas"]] = relationship(
        back_populates="usuario", cascade="all, delete-orphan"
    )


class Tarefas(Base):
    __tablename__ = "tarefas"

    id_tarefa: Mapped[int] = mapped_column(primary_key=True)
    nome: Mapped[str] = mapped_column(String(50))
    descricao: Mapped[str] = mapped_column(String(500))
    data_criacao: Mapped[datetime] = mapped_column(default=datetime.now)
    prazo: Mapped[date]
    concluida: Mapped[bool] = mapped_column(default=False)
    id_usuario: Mapped[int] = mapped_column(ForeignKey("Usuario.id"))

    usuario: Mapped["User"] = relationship(back_populates="tarefas")


# Modelos da API (Pydantic): descrevem e validam o que entra e sai

class CriarTarefa(BaseModel):
    nome: str = Field(max_length=50)
    descricao: str = Field(max_length=500)
    prazo: date


class Tarefa(CriarTarefa):
    # from_attributes permite montar este modelo a partir de um objeto do banco
    model_config = ConfigDict(from_attributes=True)

    id_tarefa: int
    id_usuario: int
    concluida: bool
    data_criacao: datetime


class AtualizarTarefa(BaseModel):
    concluida: bool


class EditarTarefa(BaseModel):
    nome: str | None = Field(default=None, max_length=50)
    descricao: str | None = Field(default=None, max_length=500)
    prazo: date | None = None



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


def get_session():
    """Abre uma sessão para cada requisição e a fecha no final."""
    with Session(engine) as session:
        yield session


def buscar_tarefa_ou_404(session: Session, id_tarefa: int) -> Tarefas:
    tarefa = session.get(Tarefas, id_tarefa)
    if tarefa is None:
        raise HTTPException(status_code=404, detail="Tarefa Não Encontrada")
    return tarefa


# Rotas - FastAPI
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