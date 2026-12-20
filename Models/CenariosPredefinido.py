from Models.CenarioTatico import CenarioTatico
from Models.BibliotecaCenarios import BibliotecaCenarios

def criar_biblioteca():

    biblioteca = BibliotecaCenarios()
    # Criar o cenário de contra-ataque e registrar na biblioteca

    # Cenario de contra-ataque
    contra_ataque = CenarioTatico(
        titulo="Contra-ataque",
        descricao="Situação de contra-ataque de três contra dois.",
        tema="transicao",
        dificuldade="facil",

        jogadores=[
            {"numero": 8, "equipa": "propria", "x": 50, "y": 50},
            {"numero": 9, "equipa": "propria", "x": 110, "y": 32},
            {"numero": 11, "equipa": "propria", "x": 110, "y": 75},
            {"numero": 4, "equipa": "adversaria", "x": 90, "y": 40},
            {"numero": 5, "equipa": "adversaria", "x": 90, "y": 65}
        ],

        pergunta="Qual a melhor decisão para explorar o espaço livre?",

        opcoes={
            "A": "Realizar um passe em profundidade",
            "B": "Recuar com a bola",
            "C": "Rematar de longa distância"
        },

        resposta_correta="A",

        feedback={
            "A": "Permite explorar o espaço nas costas da defesa.",
            "B": "Permite ao adversário reorganizar-se.",
            "C": "A distância reduz a probabilidade de finalização."
        }
    )

    biblioteca.registar("contra_ataque", contra_ataque)

    #Cenario de prossão alta
    pressao_alta = CenarioTatico(
        titulo="Pressão alta",
        descricao="O adversário inicia a construção ofensiva.",
        tema="defesa",
        dificuldade="medio",

        jogadores=[
            {"numero": 9, "equipa": "propria", "x": 85, "y": 50},
            {"numero": 7, "equipa": "propria", "x": 80, "y": 25},
            {"numero": 4, "equipa": "adversaria", "x": 100, "y": 50},
            {"numero": 5, "equipa": "adversaria", "x": 100, "y": 25}
        ],

        pergunta="Como dificultar a construção ofensiva adversária?",

        opcoes={
            "A": "Recuar para o meio-campo",
            "B": "Pressionar de forma coordenada",
            "C": "Manter os jogadores imóveis"
        },

        resposta_correta="B",

        feedback={
            "A": "Concede espaço ao adversário.",
            "B": "Reduz o espaço e as linhas de passe disponíveis.",
            "C": "Facilita a circulação de bola adversária."
        }
    )

    biblioteca.registar("pressao_alta", pressao_alta)

    # Cenario de superioridade numérica
    superioridade = CenarioTatico(
        titulo="Superioridade numérica",
        descricao="Três atacantes enfrentam dois defensores.",
        tema="ataque",
        dificuldade="dificil",

        jogadores=[
            {"numero": 10, "equipa": "propria", "x": 85, "y": 50},
            {"numero": 7, "equipa": "propria", "x": 100, "y": 20},
            {"numero": 11, "equipa": "propria", "x": 100, "y": 80},
            {"numero": 4, "equipa": "adversaria", "x": 105, "y": 40},
            {"numero": 5, "equipa": "adversaria", "x": 105, "y": 60}
        ],

        pergunta="Como aproveitar a superioridade numérica?",

        opcoes={
            "A": "Concentrar os jogadores no centro",
            "B": "Procurar uma ação individual",
            "C": "Dar largura ao ataque e circular a bola"
        },

        resposta_correta="C",

        feedback={
            "A": "Reduz o espaço disponível para atacar.",
            "B": "Desvaloriza a vantagem numérica coletiva.",
            "C": "Cria espaço e dificulta a organização defensiva."
        }
    )

    biblioteca.registar("superioridade", superioridade)

    return biblioteca