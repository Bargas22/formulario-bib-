from pydantic import BaseModel, Field
from typing import Optional, Literal

class Livro(BaseModel):
    isbn: str
    titulo: str
    autor: str
    genero: str
    ano_publicacao: int
    editora: str
    paginas: int
    status: Literal["disponivel", "emprestado"] = "disponivel"
    localizacao: str

class LivroUpdate(BaseModel):
    titulo: Optional[str] = None
    autor: Optional[str] = None
    genero: Optional[str] = None
    ano_publicacao: Optional[int] = None
    editora: Optional[str] = None
    paginas: Optional[int] = None
    status: Optional[Literal["disponivel", "emprestado"]] = None
    localizacao: Optional[str] = None

class SimulacaoPeriodo(BaseModel):
    inicial: float = Field(gt=0)
    aporte: float = Field(ge=0)
    taxa_mensal: float = Field(gt=0, description="Taxa em % (ex: 1.5 para 1.5%)")
    meses: int = Field(gt=0)

class SimulacaoMeta(BaseModel):
    inicial: float = Field(gt=0)
    aporte: float = Field(ge=0)
    taxa_mensal: float = Field(gt=0, description="Taxa em % (ex: 1.5 para 1.5%)")
    meta: float

class MesResultado(BaseModel):
    mes: int
    rendimento: float
    saldo: float
