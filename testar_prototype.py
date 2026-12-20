from Models.CenariosPredefinido import criar_biblioteca
biblioteca = criar_biblioteca()



# Teste 1 - Clonagem
cenario1 = biblioteca.obter_clone("contra_ataque")
cenario2 = biblioteca.obter_clone("contra_ataque")





assert cenario1 is not cenario2
assert vars(cenario1) == vars(cenario2) # Verifica se os atributos dos dois objetos são iguais

print("Teste 1: Clonagem - OK")


# Teste 2 - Personalização
cenario2.titulo = "Contra-ataque personalizado"
cenario2.dificuldade = "medio"

assert cenario1.titulo == "Contra-ataque"
assert cenario1.dificuldade == "facil"

print("Teste 2: Personalização - OK")


# Teste 3 - Cópia profunda
cenario2.jogadores[0]["x"] = 65

assert cenario1.jogadores[0]["x"] == 50
assert cenario2.jogadores[0]["x"] == 65

print("Teste 3: Cópia profunda - OK")


# Teste 4 - Preservação do protótipo
cenario3 = biblioteca.obter_clone("contra_ataque")

assert cenario3.titulo == "Contra-ataque"
assert cenario3.dificuldade == "facil"
assert cenario3.jogadores[0]["x"] == 50

print("Teste 4: Preservação do protótipo - OK")


# Teste 5 - Gestão dinâmica de protótipos
biblioteca.registar("contra_ataque_variante", cenario2)

variante = biblioteca.obter_clone("contra_ataque_variante")

assert variante is not cenario2
assert variante.titulo == cenario2.titulo

biblioteca.remover("contra_ataque_variante")
try:
    biblioteca.obter_clone("contra_ataque_variante")

except KeyError:
    print("Teste 5: Gestao de prototipos - OK")

else:
    raise AssertionError("O prototipo nao foi removido")

# Teste 6 - Impedir chaves duplicadas
try:
    biblioteca.registar("contra_ataque", cenario2)

except ValueError:
    print("Teste 6: Chaves duplicadas - OK")

else:
    raise AssertionError("Foi permitido um registo duplicado")

assert biblioteca.obter_clone("contra_ataque").titulo == "Contra-ataque"

# Teste 7 - Impedir titulos duplicados
cenario4 = biblioteca.obter_clone("pressao_alta")
cenario4.titulo = "PRESSÃO ALTA"

try:
    biblioteca.registar("pressao_alta_2", cenario4)

except ValueError:
    print("Teste 7: Titulos duplicados - OK")

else:
    raise AssertionError("Foi permitido um titulo duplicado")

# Teste 8 - Geracao automatica de chaves
cenario5 = biblioteca.obter_clone("pressao_alta")

cenario5.titulo = "Pressão Alta Avançada"

chave = biblioteca.registar_automaticamente(cenario5)

assert chave == "pressao_alta_avancada"

novo_cenario = biblioteca.obter_clone(chave)

assert novo_cenario.titulo == "Pressão Alta Avançada"
assert biblioteca.obter_clone("pressao_alta").titulo == "Pressão alta"

# Verificar a independencia do cenario registado
cenario5.titulo = "Outro titulo"

assert biblioteca.obter_clone(chave).titulo == "Pressão Alta Avançada"

print("Teste 8: Geracao automatica de chaves - OK")

print("\nTodos os testes foram concluidos com sucesso!")

