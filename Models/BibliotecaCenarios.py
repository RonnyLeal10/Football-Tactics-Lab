import unicodedata
import re

# Definir uma exceção personalizada para cenários insuficientes
class CenariosInsuficientesError(Exception):
    pass

# Definir a classe BiliotecaCenarios para armazenar os protótipos de cenários. 
class BibliotecaCenarios:
    def __init__(self):
        self._prototipos={}
    # Metodo de registar um prototipo na biblioteca, associando-o a uma chave única
    def registar(self, chave, prototipo):

        if chave in self._prototipos:
            raise ValueError("Ja existe um cenario com esta chave.")

        for cenario in self._prototipos.values():
            if cenario.titulo.strip().casefold() == prototipo.titulo.strip().casefold():
                raise ValueError("Ja existe um cenario com este titulo.")
        self._prototipos[chave] = prototipo

    # Metodo de registo automático
    def registar_automaticamente(self, prototipo):
        chave = self.gerar_chave(prototipo.titulo)
        self.registar(chave, prototipo.clone())
        return chave


    # Metodo de remover um prototipo da biblioteca com base na chave fornecida 
    def remover(self, chave):
        del self._prototipos[chave]

    # Metodo de obter um clone de um prototipo registrado na biblioteca com base na chave fornecida
    def obter_clone(self, chave):
        return self._prototipos[chave].clone()
    

    # Metodo para gerar uma chave única a partir do título
    def gerar_chave(self, titulo):

        chave = unicodedata.normalize("NFKD", titulo)
        chave = chave.encode("ascii", "ignore").decode("ascii")
        chave = chave.lower()
        chave = re.sub(r"[^a-z0-9]+", "_", chave)
        chave = chave.strip("_")

        if not chave:
            raise ValueError("O titulo nao permite gerar uma chave valida.")

        return chave

    # Metodo para selecionar cenarios com base no tema, dificuldade e quantidade desejada
    def selecionar_cenarios(self, tema, dificuldade, quantidade):
        if type(quantidade) is not int or quantidade < 1:
            raise ValueError("A quantidade deve ser um inteiro positivo.")
        
        chaves = []
        # Iterar sobre os protótipos registrados na biblioteca e verificar se o tema e a dificuldade correspondem aos critérios fornecidos
        for chave, cenario in self._prototipos.items():
            if cenario.tema == tema and cenario.dificuldade == dificuldade:
                chaves.append(chave)
        # Verificar se a quantidade de cenários encontrados é suficiente para atender à solicitação
        if len(chaves) < quantidade:
            raise CenariosInsuficientesError(
                f"Foram solicitados {quantidade} cenários, "
                f"mas existem apenas {len(chaves)} disponíveis."
            )

        return [
            self.obter_clone(chave)
            for chave in chaves[:quantidade]
        ]
    

    