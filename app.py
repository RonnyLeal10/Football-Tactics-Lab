from flask import Flask, render_template, jsonify, request
from Models.CenariosPredefinido import criar_biblioteca
from Models.FootballTacticsFacade import FootballTacticsFacade
from Models.Atividade import ConfiguracaoInvalidaError
from Models.BibliotecaCenarios import CenariosInsuficientesError

app=Flask(__name__)
biblioteca_cenario = criar_biblioteca()
facade = FootballTacticsFacade(biblioteca_cenario)

@app.route("/")
def inicio():
    return "Bem-vindo ao Footbal Tactics Lab"


# Routa para a configuração
@app.route("/config", methods=["GET"])
def configuracao():
    return render_template("config.html")


# Routa para informar os parametros a Inven!RA
@app.route("/json-params",methods=["GET"])
def parametros_json():
    parametros=[
        {"name": "tema", "type":"text/plain"},
        {"name":"dificuldade", "type":"text/plain"},
        {"name":"num_cenarios", "type":"text/plain"},
        {"name":"tempo_limite", "type":"text/plain"},
    ]
    return jsonify(parametros)

# Routa de deploy
@app.route("/deploy", methods=["GET"])
def disponibilizar_atividade():
    activity_id=request.args.get("activityID")

    if not activity_id:
        return jsonify({"erro": "Identificador da atividade em falta"}), 400

    url_atividade = request.host_url.rstrip("/") + "/atividade?id=" + activity_id

    return url_atividade


#
@app.route("/analytics-list", methods=["GET"])
def lista_analiticas():
    analiticas = {
        "qualAnalytics": [
            {
                "name": "Feedback tático",
                "type": "text/plain"
            },
            {
                "name": "Relatório da atividade",
                "type": "URL"
            }
        ],
        "quantAnalytics": [
            {
                "name": "Pontuação final",
                "type": "integer"
            },
            {
                "name": "Atividade concluída",
                "type": "boolean"
            }
        ]
    }

    return jsonify(analiticas)


@app.route("/analytics", methods=["POST"])
def obter_analiticas():
    dados = request.get_json(silent=True)

    if not isinstance(dados, dict) or not dados.get("activityID"):
        return jsonify({"erro": "Identificador da atividade em falta"}), 400

    resultados = [
        {
            "inveniraStdID": "1001",
            "quantAnalytics": [
                {
                    "name": "Pontuação final",
                    "type": "integer",
                    "value": 80
                },
                {
                    "name": "Atividade concluída",
                    "type": "boolean",
                    "value": True
                }
            ],
            "qualAnalytics": [
                {
                    "name": "Feedback tático",
                    "type": "text/plain",
                    "value": "Boa leitura do cenário ofensivo."
                },
                {
                    "name": "Relatório da atividade",
                    "type": "URL",
                    "value": "https://example.com/relatorios/1001"
                }
            ]
        }
    ]

    return jsonify(resultados)


@app.route("/prototype/<chave>", methods=["GET"])
def demonstrar_prototype(chave):

    try:
        cenario = biblioteca_cenario.obter_clone(chave)

    except KeyError:
        return jsonify({"erro": "Cenario inexistente"}), 404

    dificuldade = request.args.get("dificuldade")

    if dificuldade:
        if dificuldade not in ["facil", "medio", "dificil"]:
            return jsonify({"erro": "Dificuldade invalida"}), 400

        cenario.dificuldade = dificuldade

    return jsonify(vars(cenario))


# Rota para o padrão Façade
@app.route("/facade", methods=["GET"])
def demonstrar_facade():
    tema = request.args.get("tema")
    dificuldade = request.args.get("dificuldade")

    try:
        num_cenarios = int(request.args.get("num_cenarios", ""))
        tempo_limite = int(request.args.get("tempo_limite", ""))
    except ValueError:
        return jsonify({
            "erro": "O número de cenários e o tempo limite devem ser inteiros."
        }), 400

    try:
        atividade = facade.preparar_atividade(
            tema, dificuldade, num_cenarios, tempo_limite
        )

    except ConfiguracaoInvalidaError as erro:
        return jsonify({"erro": str(erro)}), 400

    except CenariosInsuficientesError as erro:
        return jsonify({"erro": str(erro)}), 422

    return jsonify({
        "tema": atividade.tema,
        "dificuldade": atividade.dificuldade,
        "num_cenarios": atividade.num_cenarios,
        "tempo_limite": atividade.tempo_limite,
        "cenarios": [
            {
                "titulo": cenario.titulo,
                "descricao": cenario.descricao,
                "tema": cenario.tema,
                "dificuldade": cenario.dificuldade,
                "jogadores": cenario.jogadores,
                "pergunta": cenario.pergunta,
                "opcoes": cenario.opcoes
            }
            for cenario in atividade.cenarios
        ]
    })


if __name__ == "__main__":
    app.run(debug=True)