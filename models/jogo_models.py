# Importa o objeto db de 'db', que fornece as funcionalidades do SQLAlchemy para interagir com o banco de dados
from db import db  

# Define a classe Jogo que representa a tabela 'jogos' no banco de dados
class Jogo(db.Model):  
    # Define o nome da tabela no banco de dados
    __tablename__ = 'jogos'  

    # Define as colunas da tabela 'jogos'
    id = db.Column(db.Integer, primary_key=True)  # Coluna para o ID do Jogo, chave primária
    titulo = db.Column(db.String(80), nullable=False)  # Coluna para o titulo do Jogo, não pode ser nulo
    genero = db.Column(db.String(80), nullable=False)  # Coluna para a genero do Jogo, não pode ser nulo
    desenvolvedor = db.Column(db.String(80), nullable=False)  # Coluna para o desenvolvedor do Jogo, não pode ser nulo
    plataforma = db.Column(db.String(80), nullable=False)  # Coluna para a plataforma do Jogo, não pode ser nulo

    # Método para retornar os dados do Jogo como um dicionário
    def json(self):  
        return {
            'id': self.id,  # ID do Jogo
            'titulo': self.titulo,  # titulo do Jogo
            'genero': self.genero,  # genero do Jogo
            'desenvolvedor': self.desenvolvedor,  # desenvolvedor do Jogo
            'plataforma': self.plataforma  # plataforma do Jogo
        }
