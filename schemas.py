from datetime import date, datetime

from pydantic import BaseModel, ConfigDict, Field


# Modelos da API (Pydantic): descrevem e validam o que entra e sai
class CriarTarefa(BaseModel):
    nome: str = Field(max_length=50)
    descricao: str = Field(max_length=500)
    prazo: date


class Tarefa(CriarTarefa):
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