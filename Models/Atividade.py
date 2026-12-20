# Definir uma exceção personalizada para configuração inválida
class ConfiguracaoInvalidaError(Exception):
    pass

# Definir a classe Atividade para representar uma atividade com seus atributos e métodos
class Atividade:
    def __init__(self, tema, dificuldade, num_cenarios, tempo_limite):
        self.cenarios = []
        self.tema = tema
        self.dificuldade = dificuldade
        self.num_cenarios = num_cenarios
        self.tempo_limite = tempo_limite
        self.validar_configuracao()

    # Metodo para adicionar um cenário à atividade 
    def adicionar_cenario(self, cenario):
        if len(self.cenarios) >= self.num_cenarios:
            raise ValueError("A atividade já possui o número máximo de cenários.")

        if cenario.tema != self.tema or cenario.dificuldade != self.dificuldade:
            raise ValueError("O cenário não corresponde à configuração da atividade.")

        self.cenarios.append(cenario)

    # Metodo para validar a configuração da atividade, verificando se os atributos estão dentro dos limites aceitáveis
    def validar_configuracao(self):
        if self.tema not in ["ataque", "defesa", "transicao"]:
            raise ConfiguracaoInvalidaError("Tema inválido.")

        if self.dificuldade not in ["facil", "medio", "dificil"]:
            raise ConfiguracaoInvalidaError("Dificuldade inválida.")

        if type(self.num_cenarios) is not int or not 1 <= self.num_cenarios <= 20:
            raise ConfiguracaoInvalidaError(
            "O número de cenários deve ser um inteiro entre 1 e 20."
        )

        if type(self.tempo_limite) is not int or not 1 <= self.tempo_limite <= 60:
            raise ConfiguracaoInvalidaError(
                "O tempo limite deve ser um inteiro entre 1 e 60 minutos."
            )