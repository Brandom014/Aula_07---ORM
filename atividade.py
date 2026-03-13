from sqlalchemy import create_engine
from sqlalchemy import Column, Integer, String, Float, Boolean
from sqlalchemy.orm import declarative_base
from sqlalchemy.orm import sessionmaker

Base = declarative_base()

class Alunos(Base):
    __tablename__ = "escola"

    id = Column(Integer, primary_key=True)
    nome = Column(String(100))
    idade = Column(Integer)
    curso = Column(String(100))

    def __init__(self, nome, idade, curso):
        self.nome = nome
        self.idade = idade
        self.curso =  curso

    def __repr__(self):
        return f"Aluno (id={self.id} - nome = {self.nome} - idade = {self.idade} - curso = {self.curso})"
    
engine = create_engine("sqlite:///escola.db", echo=False)
Base.metadata.create_all(engine)
Session = sessionmaker(bind=engine)
session = Session()

#aluno = Aluno("Anderson", 18, "Front-end")
#aluno2 = Aluno("Breno", 17, "Back-end")
#aluno3 = Aluno("Raul", 17, "Front-end")
#aluno4 = Aluno("Brandom", 17, "Back-end")
#aluno5 = Aluno("Thiago", 17, "Back-end")

#session.add(aluno)
#session.add(aluno2)
#session.add(aluno3)
#session.add(aluno4)
#session.add(aluno5)
#session.commit()

#Listar alunos
alunos = session.query(Alunos).all()
#for aluno in alunos:
#    print(aluno)

#Atualizar o curso
buscar_alunos_update = session.query(Alunos).filter(Alunos.id == 1).first()
#buscar_alunos_update.curso = "Back-end com Gabriel"
#session.commit()

aluno_remover = session.query(Alunos).filter(Alunos.id == 2).first()
session.delete(aluno_remover)
session.commit()