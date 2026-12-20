import unittest

from Models.CenariosPredefinido import criar_biblioteca
from Models.FootballTacticsFacade import FootballTacticsFacade
from Models.Atividade import ConfiguracaoInvalidaError
from Models.BibliotecaCenarios import CenariosInsuficientesError


class TestFootballTacticsFacade(unittest.TestCase):

    def setUp(self):
        self.biblioteca = criar_biblioteca()
        self.facade = FootballTacticsFacade(self.biblioteca)

    def test_preparar_atividade(self):
        atividade = self.facade.preparar_atividade(
            "ataque", "dificil", 1, 15
        )

        self.assertEqual(atividade.tema, "ataque")
        self.assertEqual(atividade.dificuldade, "dificil")
        self.assertEqual(atividade.num_cenarios, 1)
        self.assertEqual(atividade.tempo_limite, 15)
        self.assertEqual(len(atividade.cenarios), 1)
        self.assertEqual(
            atividade.cenarios[0].titulo,
            "Superioridade numérica"
        )

    def test_cenarios_insuficientes(self):
        with self.assertRaises(CenariosInsuficientesError):
            self.facade.preparar_atividade(
                "ataque", "dificil", 5, 15
            )

    def test_tema_invalido(self):
        with self.assertRaises(ConfiguracaoInvalidaError):
            self.facade.preparar_atividade(
                "invalido", "dificil", 1, 15
            )

    def test_dificuldade_invalida(self):
        with self.assertRaises(ConfiguracaoInvalidaError):
            self.facade.preparar_atividade(
                "ataque", "invalida", 1, 15
            )

    def test_numero_cenarios_invalido(self):
        with self.assertRaises(ConfiguracaoInvalidaError):
            self.facade.preparar_atividade(
                "ataque", "dificil", 0, 15
            )

    def test_tempo_limite_invalido(self):
        with self.assertRaises(ConfiguracaoInvalidaError):
            self.facade.preparar_atividade(
                "ataque", "dificil", 1, 61
            )

    def test_atividades_independentes(self):
        atividade1 = self.facade.preparar_atividade(
            "ataque", "dificil", 1, 15
        )

        atividade2 = self.facade.preparar_atividade(
            "ataque", "dificil", 1, 15
        )

        self.assertIsNot(atividade1, atividade2)

        cenario1 = atividade1.cenarios[0]
        cenario2 = atividade2.cenarios[0]

        self.assertIsNot(cenario1, cenario2)

        cenario1.jogadores[0]["x"] = 20

        self.assertEqual(cenario2.jogadores[0]["x"], 85)

        novo_clone = self.biblioteca.obter_clone(
            "superioridade"
        )

        self.assertEqual(novo_clone.jogadores[0]["x"], 85)


class TestFacadeHTTP(unittest.TestCase):

    def setUp(self):
        from app import app
        self.cliente = app.test_client()

    def test_pedido_valido(self):
        resposta = self.cliente.get(
            "/facade?tema=ataque&dificuldade=dificil"
            "&num_cenarios=1&tempo_limite=15"
        )

        self.assertEqual(resposta.status_code, 200)
        dados = resposta.get_json()
        self.assertEqual(len(dados["cenarios"]), 1)

    def test_cenarios_insuficientes(self):
        resposta = self.cliente.get(
            "/facade?tema=ataque&dificuldade=dificil"
            "&num_cenarios=5&tempo_limite=15"
        )

        self.assertEqual(resposta.status_code, 422)

    def test_configuracao_invalida(self):
        resposta = self.cliente.get(
            "/facade?tema=ataque&dificuldade=dificil"
            "&num_cenarios=0&tempo_limite=15"
        )

        self.assertEqual(resposta.status_code, 400)

if __name__ == "__main__":
    unittest.main()
