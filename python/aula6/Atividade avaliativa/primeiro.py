
#Atividade 1
# print("Olá por favor informar o modelo do veículo e a placa")
# modelo=(input("Informe o modelo do seu veículo: \n"))
# placa=int(input("Informe a sua placa: \n"))

# print("Veiculo", modelo, "de placa", placa, "Registrado no sistema. Boa viagem!")

#Atividade 2
# capacidade=float(input(f"Digite a capacidade do tanque de combustivel:"))
# consumo=float(input(f"Digite o consumo da maquina:"))
# total=(capacidade / consumo)
# print("O resultado é:", total,)

# #Atividade 3
# dolar= float(input(f"Digite o valor em dolar:"))
# dolaratual= float(input(f"digite o valor atual do dolar:"))
# frete= dolar * dolaratual
# print("Esse é o seu frete em real:", frete)

#Atividade 4
# print("Calcularemos o seu tempo de entrega!")
# entrega 1= float(input(f"Digite o tempo da entrega:"))
# entrega 2= float(input(f"Digite o tempo da segunda entrega:"))
# entrega 3= float(input(f"Digite o tempo da terceira entrega:"))
# média= (entrega1+entrega2+entrega3) /3
# print("Sua média de entregas por hora é:",média)

# # #Atividade 5
# peso=(input("Digite o peso dos caminhões em toneladas:"))
# if peso>=10:
#      print("Carga leve")
# elif peso<=25:
#      print("Carga padrão")
# else:
#     print("ALERTA: Excesso de peso!!")

# #Atividade 6
# destino= input("Digite o seu destino (N/S):")
# if destino =="N":
#      print("Região Norte")
# elif destino=="S":
#      print("Região Sul")
# else:
#      ("Região Internacional")

#Atividade 7
# checklist= (input("checklist concluído?(sim/não):"))
# motorista= (input("Motorista identificado?(sim/não):"))
# if checklist == "sim" and motorista == "sim":
#     print("Saída autorizada!")
# else:
#     print("Saída não autorizada!")

#Atividade 8
# agendadas = int(input("Digite a quantidade de entregas agendadas:"))
# atrasadas = int(input("Digite a quantidade de entregas atrasadas:"))
# entregas = atrasadas / agendadas * 100
# if entregas>10:
#      print(f"Necessário otimizar rotas!")
# else:
#      print(f"logística eficiente")


#Atividade 9
# pressão=int(input("Digite a carga do pneu:"))
# if pressão<=110:
#      print("Não está no recomendado")
# elif pressão>= 100:
#      print("Não está no recomendado")
# else:
#      print("Pressão recomendada!")

# Foco: for e while
# 10.Contagem de Embarque: Use um for para fazer uma contagem regressiva de 5
# até 1 para o fechamento do portão de embarque e finalize com "Portão Trancado!".
# 11. Somatório de Fretes (Acumulador): Use um while para pedir o valor do frete de
# vários pedidos.
# ○ O loop para quando o usuário digitar 0. No fim, mostre o faturamento total
# acumulado.

# 12.Monitoramento de Frota: Use um for para pedir a quilometragem de 5 veículos
# diferentes.
# ○ Ao final, mostre qual foi a maior quilometragem registrada.
# 13.Sistema de Rastreio: Crie um while que peça o código de acesso do rastreador
# ("track99").
# ○ Enquanto o usuário errar, diga "Acesso Negado". Ele tem 3 tentativas. Se
# esgotar, exiba "Rastreamento Bloqueado".


#Atividade 10
for i in range(6,0,-1):
    print(i)
    print("Portão trancado!")

#Atividade 11
total =0
while True:
    valor = float(input("Digite o valor do frete"))
    if valor == 0:
        break
    total += valor
    print("Faturamento total:", total)

#Exercicio 12

maior = 0
for i in range(5):
    km=float(input("Digite a quilometragem:"))

    if km > maior:
        maior = km
print("Maior quilometragem:", maior)

#Exercicio 13

tentativa = 0
while tentativa < 3:
    código = input("Digiteo código para acesso:")
if código == "track99":
        print("Acesso permitido")
        break
else:
        print("Acesso negado")
        tentativa +=1
if tentativa ==3:
        print("Rastreamento concluido")