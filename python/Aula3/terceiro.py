#Condições Lógicas
#if: "Se" (a condição for verdadeira).
#elif: "Senão, se (usado para múltiplas condições")
# else: "Senão" (executa e nemhuma das anteriores for verdadeira).

# print("Verificar Maioridade")
# idade = int(input("Digite sua idade"))

# if idade >=18:
#     print("Você é Adulto")
# elif idade >=16:
#     print("Você não é Adulto mas pode votar")

# else:
# print("Você é adolescente")

    #Sinais de >Maior e >=Maior Igual
    #Sinais de <Menor e <=Menor igual
    #Sinais de == Igual

#Exemplo 2

# print("Loja")
# print("Bem-Vindo ao sistema da Gabrielli")
# print("Opções:")
# print("1 - Sapatos")
# print("2 - Roupas")
# print("3 - perfumes")

# escolha= int(input("Digite sua escolha pelo número da opção:"))
# if escolha == 1:
#     print("Você escolheu Sapatos")
#     v1 = float(input("Digite o valor do produto:"))
#     qt1 = int(input("Digite a quantidade desejada: "))
#     total = v1 * qt1
#     print("Sua compra de sapatos foi um total de : ", total)
# elif escolha == 2:
#     print("Você escolheu Roupas")
#     v1 = float(input("Digite o valor do produto:"))
#     qt1 =int(input("Digite a quantidade desejada: "))
#     total = v1 * qt1
#     print("Sua compra de roupas foi um total de : " ,total)
# elif escolha == 3:
#     print("Você escolheu Perfumes")
#     v1 = float(input("Digite o valor do produto:"))
#     qt1 = int(input("Digite a quantidade desejada: "))
#     total = v1 * qt1
#     print("Sua compra de Prfumes foi um total de : " , total)
# else:
#     print("Obrigado por utilizar o sistema da Gabrielli")


#Exemplo 3
# print("Escolha uma opção para iniciar o sistema")
# print("Séries = S")
# print("Filmes = F")
# categoria = input("Digite sua categoria")
# if categoria == "S":
#     print("Você escolheu por Séries")
# elif categoria == "F":
#     print("Você escolheu por Filmes")
# else:
#     print("obrigado por escolher uma das categorias")

#Exercício 1
#Crie um algoritmo que simule uma calculadora e que por opção de escolha permita calcular os operadores.
#Ex: Ao escolher a opção 1, ele irá calcular a soma e assim por diante

# print("Bem-Vinda a minha calculadora")
# print("Oque você deseja calcular")
# print("escolhas para sua conta")
# print("1 - soma")
# print("2 - subtração")
# print("3 - Multiplicação")
# print("4 - divisão")

# escolha=int(input("Digite sua escolha pelo número de opção"))
# if escolha == 1:
#     print("Você quer somar então vamos somar")
#     v1 = float(input("Digite o valor 1 que você quer somar"))
#     v2 = float(input("Digite o valor 2 que você quer somar"))
#     resultado = v1 + v2
#     print("Sua soma tem o resultado final é", resultado)
# elif escolha == 2:
#     print("Você quer subtrair então vamos subtrair")
#     v1 = float(input("Digite o valor 1 que você quer subtrair"))
#     v2 = float(input("DIgite o valor 2 que você quer subtrair"))
#     resultado = v1 - v2
#     print("Sua subtração tem o resultado final é" , resultado)
# elif escolha == 3:
#     print("Você quer multiplica então vamos multiplicar")
#     v1 = float(input("Digite o valor 1 que você quer multiplicar"))
#     v2 = float(input("Digite o valor 2 que você quer multiplicar"))
#     resultado = v1 * v2
#     print("Sua multiplicação tem o resultado final é" , resultado)
# elif escolha == 4:
#     print("Você quer dividir então vamos dividir")
#     v1 = float(input("Digite o valor 1 que você quer dividir"))
#     v2 = float(input("Digite o valor 2 que você quer dividir"))
#     resultado = v1 / v2
#     print("Sua divisão tem o resultado final é " , resultado)

# else:
#     print("Obrigado por escolher uma das 4 categorias")


    #Exercício 2
    #Calculo de idade:Devo apresentar o nome, curso, data de nascimento (ano) e presentar su idade no final.

# print("Bem vindo ao calculo de idade")
# nome = input("Digite seu nome: n/ ")
# curso = input("Digite seu curso: n/ ")
# nascimento = float(input("Digite seu ano de nascimento: n/"))
# idade = 2026 - nascimento
# print("Sua idade é:", idade)

#Exercício 3 
#Calcular gorjetas recebe o valor da conta de um resaurante e retorne o valor da gorjeta(considerando 10% do valor da conta).
#Atendimento em mesa com garçom 10%
#Atendimento em mesa sem garçom 5%


valor = float(input("Digite o valor da conta: n/"))
gorjeta = valor * (10/100)
























































