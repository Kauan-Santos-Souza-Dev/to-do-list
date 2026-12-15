from datetime import date, datetime
 
from sqlalchemy import ForeignKey, String
from sqlalchemy.orm import Mapped, mapped_column, relationship
 
from database import Base
 
 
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