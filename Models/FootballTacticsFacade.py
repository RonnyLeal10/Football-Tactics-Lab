from Models.Atividade import Atividade

# Definir a classe para fornecer uma interface simplificada para criar atividades de futebol
class FootballTacticsFacade:
    def __init__(self, biblioteca):
        self._biblioteca = biblioteca

    # Metodo para preparar uma atividade com base nos parâmetros fornecidos
    def preparar_atividade(self, tema, dificuldade, num_cenarios, tempo_limite):
        atividade = Atividade(
            tema, dificuldade, num_cenarios, tempo_limite
        )

        cenarios = self._biblioteca.selecionar_cenarios(
            tema, dificuldade, num_cenarios
        )

        for cenario in cenarios:
            atividade.adicionar_cenario(cenario)

        return atividade



        