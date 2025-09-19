from sqlalchemy import Column, Integer, String, Text
from geoalchemy2 import Geometry
from .database import Base


class PontoColeta(Base):
    __tablename__ = "pontos_de_coleta"

    id = Column(Integer, primary_key=True, index=True)
    nome = Column(String, index=True, nullable=False)
    descricao = Column(Text, nullable=True)

    # Campo crucial para dados geográficos.
    # SRID 4326 é o padrão para coordenadas GPS (WGS 84).
    localizacao = Column(Geometry(geometry_type='POINT', srid=4326), nullable=False)