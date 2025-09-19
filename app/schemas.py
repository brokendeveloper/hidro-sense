from pydantic import BaseModel, Field
from typing import Optional, Dict, Any

# Schema base com os campos comuns
class PontoColetaBase(BaseModel):
    nome: str = Field(..., min_length=3, max_length=100, examples=["Ponto de Coleta 1 - Rio Capibaribe"])
    descricao: Optional[str] = Field(None, examples=["Próximo à Ponte da Boa Vista"])

# Schema para criação (o que a API recebe no POST)
class PontoColetaCreate(PontoColetaBase):
    # Usamos um dicionário para receber as coordenadas no padrão GeoJSON
    localizacao: Dict[str, Any] = Field(..., examples=[{"type": "Point", "coordinates": [-34.8813, -8.0578]}])

# Schema para leitura (o que a API retorna no GET)
class PontoColeta(PontoColetaBase):
    id: int

    class Config:
        # Permite que o Pydantic leia os dados mesmo que não seja um dict,
        # mas um objeto ORM (nosso modelo PontoColeta)
        from_attributes = True