#========================================
# Avaliador de Crédito Simplificado
# Autor: Julian Luhring
# Desenvolvido para reforçar os conhecimentos aprendidos durante o Bootcamp de Backend com Python da DIO em parceria com Luiza Labs
#========================================

print("Bem-vindo ao Avaliador de Crédito Simplificado!")
print("Por favor, responda às seguintes perguntas para avaliarmos seu crédito.\n")

# Coleta de dados do usuário
nome = input("Qual o seu nome? ")
idade = int(input("Qual a sua idade? "))
renda_mensal = float(input("Qual a sua renda mensal (em R$)? "))
dividas = float(input("Qual o valor total das suas dívidas (em R$)? "))
profissao = input("Qual a sua profissão? ")
score = int(input("Qual o seu score de crédito (0-1000)? "))

# Critérios de avaliação
score_bom = score >=700
tem_renda = renda_mensal > 0
idade_minima = idade >= 18
sem_dividas = dividas == 0
profissao_estavel = ("analista" in profissao) or ("desenvolvedor" in profissao) or ("engenheiro" in profissao) or ("professor" in profissao)
renda_suficiente = (renda_mensal - dividas) >= 2000
perfil_ideal = (idade_minima and score_bom and renda_suficiente) and not ("estagiario" in profissao)

# Avaliação final
print("\nANALISANDO SEU PERFIL DE CRÉDITO...\n")

print("Possui renda declarada?......................: ", tem_renda)
print("Idade mínima (18+)?..........................: ", idade_minima)
print("Sem dívidas ativas?..........................: ", sem_dividas)
print("Score de crédito bom (>=700)?................: ", score_bom)
print("Profissão estável?...........................: ", profissao_estavel)
print("Renda líquida suficiente?....................: ", renda_suficiente)
print("Possui renda declarada.......................: ", tem_renda)
print("Nome e profissão são o mesmo objeto?.........: ", nome is profissao)
print("Perfil ideal para crédito?...................: ", perfil_ideal)

print("\nAnálise concluída para o usuário:", nome)
print("\nObrigado por utilizar o Avaliador de Crédito Simplificado\n")