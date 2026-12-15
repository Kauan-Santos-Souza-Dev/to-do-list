from sqlalchemy import create_engine
from sqlalchemy.orm import DeclarativeBase, Session
 
# Cria o engine do banco de dados SQLite
engine = create_engine("sqlite:///dados.db", echo=False)
 
# "Classe base de todos os modelos (tabelas) do banco.
class Base(DeclarativeBase):
    pass 
 
def get_session():
    """Abre uma sessão para cada requisição e a fecha no final."""
    with Session(engine) as session:
        yield session
 