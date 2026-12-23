import os
import sys

from sqlalchemy import create_engine, Column, Integer, String, Float
from sqlalchemy.orm import declarative_base, sessionmaker

Base = declarative_base()

class Record(Base):
    __tablename__ = 'records'
    id        = Column(Integer, primary_key=True)
    fert      = Column(String)
    year      = Column(Integer)
    area      = Column(Float)
    norm      = Column(Float)
    increase  = Column(Float)
    need      = Column(Float)
    cost      = Column(Float)

def db_path():
    base = os.path.dirname(sys.executable if getattr(sys, 'frozen', False)
                           else os.path.abspath(__file__))
    return os.path.join(base, 'harvest.db')


engine = create_engine(f'sqlite:///{db_path()}')
Base.metadata.create_all(engine)
session = sessionmaker(bind=engine)()

FERTILIZERS = {
    'Азотные':   (120, 45),
    'Фосфорные': (80, 60),
    'Калийные':  (100, 50),
}