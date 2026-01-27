from sqlalchemy import Column, Integer, String
from database import Base

class MicrodadosCenso(Base):
    __tablename__ = "microdados_censo"

    id = Column(Integer, primary_key=True)

    no_entidade = Column(String)
    co_entidade = Column(Integer)

    no_uf = Column(String)
    sg_uf = Column(String)
    co_uf = Column(Integer)

    no_municipio = Column(String)
    co_municipio = Column(Integer)

    no_mesorregiao = Column(String)
    co_mesorregiao = Column(Integer)

    no_microrregiao = Column(String)
    co_microrregiao = Column(Integer)

    no_regiao = Column(String)
    co_regiao = Column(Integer)

    nu_ano_censo = Column(Integer)

    qt_mat_bas = Column(Integer)
    qt_mat_prof = Column(Integer)
    qt_mat_eja = Column(Integer)
    qt_mat_esp = Column(Integer)
    qt_mat_fund = Column(Integer)
    qt_mat_inf = Column(Integer)
    qt_mat_med = Column(Integer)
    qt_mat_zr_na = Column(Integer)
    qt_mat_zr_rur = Column(Integer)
    qt_mat_zr_urb = Column(Integer)

    qt_mat_total = Column(Integer)
