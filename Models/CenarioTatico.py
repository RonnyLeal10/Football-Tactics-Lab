# 
from Models.prototype import Prototype 
from copy import deepcopy

class CenarioTatico(Prototype):
    # Inicialização do objeto CenarioTatico com os atributos fornecidos
    def __init__(self, titulo, descricao, tema, dificuldade, jogadores, pergunta, opcoes, resposta_correta, feedback):
        self.titulo = titulo
        self.descricao = descricao
        self.tema = tema
        self.dificuldade = dificuldade
        self.jogadores = jogadores
        self.pergunta = pergunta
        self.opcoes = opcoes
        self.resposta_correta = resposta_correta
        self.feedback = feedback

    # Implementação do método clone e criar uma cópia profunda do objeto CenarioTatico
    def clone(self):
        return deepcopy(self)
