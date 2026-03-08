"""
Exemplo de modelo SQLModel.
Copie este padrão para criar novos modelos.
"""
from sqlmodel import SQLModel, Field
from typing import Optional
from datetime import datetime

# Modelo base com campos compartilhados
class ExemploBase(SQLModel):
    nome: str = Field(min_length=1, max_length=100)
    descricao: Optional[str] = None

# Modelo do banco de dados (tabela real)
class Exemplo(ExemploBase, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    criado_em: datetime = Field(default_factory=datetime.utcnow)

# Schema de criação (entrada da API)
class ExemploCreate(ExemploBase):
    pass

# Schema de leitura (saída da API)
class ExemploRead(ExemploBase):
    id: int
    criado_em: datetime
