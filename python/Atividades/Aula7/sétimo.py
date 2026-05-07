#Correção

#Exercicio 1
print("Registro de Veículo")
modelo_veiculo = input("Informe é o modelo do Veículo?")
placa_veiculo = input("Informe a placa do Veículo?")
print(f"Veículo {modelo_veiculo} de placa {placa_veiculo} registrado no sistema. Boa viagem!")

#Exercicio 2
print("Cálculo de Autonomia")
capacidade_tanque = float(input("Digite a capacidade do tanque em litros"))
consumo_medio = float(input("Digite o consumo do caminhão em km/"))
distancia_total = capacidade_tanque * consumo_medio
print(f"Capacidade {capacidade_tanque} do tanque e sua distancia {consumo_medio} em médi KM/L e o total {distancia_total}")

#Exercicio 3
print("Conversor de Moeda (Frete Internacional)")
valor_frete = float(input("Valor de frete em Dolar"))
conversão_real = float(input("Valor da taxa em reais"))
total_conversão = valor_frete *conversão_real
print(f"O valor do frete foi {valor_frete} e a taxa aplicada foi de {conversão_real} e o total do frete {total_conversão:.2f}") #:.2f para exibir com duas casas decimais
print("O valor do frete foi", valor_frete, "E a taxa aplicada foi de",conversão_real, "e o total do frete", round (total_conversão,2)) #round para exibir com duas casas decimais

#Exercicio 4
print("Média de Entregas")
rota1 = int(input("Digite a primeira rota em horas"))
rota2 = int(input("Digite a segunda rota em horas"))
rota3 = int(input("Digite a terceira rota em horas"))
media_rota = (rota1 + rota2 + rota3) /3
print(f"A média de entregas das rotas realizadas foi de... {media_rota:.2f}")

#Exercicio 5
print("Monitor de Carga - Peso em toneladas")
peso_caminhao = float(input("Informe o peso do caminhão em Toneladas"))
if peso_caminhao <= 10:
    print("Carga leve -)")
elif peso_caminhao < 25:
    print("Carga padrão --)")
elif peso_caminhao >=25:
    print("ALERTA DE PESO! ---)")
else:
    print("Digite outro valor----)")

#Exercicio 6
print("Classificador de Destino - Código de Cargas")
print("Código de Cargas = N - Norte S - Sul e Outros Internacionais")
codigo_carga = input("Inserir o código da carga em N ou S ou O").upper()
if codigo_carga == "N":
    print("Região Norte")
elif codigo_carga == "S":
    print("Região Sul")
elif codigo_carga == "O":
    print("Região Internacional")
else:
    print("Região Internacional")

#Exercicio 7
print("Liberação de Saída - Checklist e Motorista")
checklist = input("O checklist foi realizado (Concluído ou Não Concluído)")
motorista = input("O motorista foi identificado (Sim ou Não)")
#and = verdadeiro verdadeiro
#or = verdadeiro e falso
if checklist == "Concluído" and motorista == "Sim":
    print("Iniciar Rota - Boa viagem")
else:
    print("Voltar e realizar o checklist! :(")

#Exercicio 8
print("Cálculo de Atrasos")
entregas_agendadas = int(input("Quantidade de entregas agendadas"))
entregas_atrasadas = int(input("Quantidade de entregas com atraso"))
total= entregas_atrasadas / entregas_agendadas
if total >0.1:
    print("Necessário otimizar rotas")
else:
    print("Logística eficiente")

#Exercicio 9
print("Validação de Calibragem - Pressão dos pneus")
carga_pressao = float(input("Digite a medida da pressão em PSI dos pneus"))
if carga_pressao <=100:
    print("Abaixo do recomendado")
elif carga_pressao >110:
    print("Acima do recomendado")
else:
    print("Dentro do padrão recomendado")

#Exercicio 10
import time
print("Contagem de Embarque")
for embarque in range(5,0,-1):
    time.sleep(1)
    print(f"Embarque em: :) {embarque}")

#Exercicio 11
print("Somatório de Frete (Acumulador)")
faturamento = 0
frete = 1

while frete != 0:
    frete = float(input("Valor do Frete ou 0 para encerrar"))
    faturamento += frete
    print(f"Faturamento total foi de {faturamento}")


#Exercicio 12
print("Monitoramento de Frota - Quilometragem")
maior_km = 0
for i in range(1,6):
    km = float(input(f"Digite a quilometragem do veículo {i}"))
    if km > maior_km:
        maior_km = km
print(f"A maior quilometragem registrada foi de {maior_km} km")

print("Monitoramento de Frota - Km - Versão 2.0")

#Exercicio 13
print("Sistema de Rastreio")
erros = 0
tentativas = 3

while erros != 3:
    codigo = input("Insira o código de acesso")
    if codigo != "track99":
        erros = erros + 1
        tentativas = tentativas - 1
        print(f"Codigo incorreto você possui {tentativas}")
    else:
        break
    if erros == 3:
        print("Rastreamento bloqueado!")
    else:
        print("Acesso liberado :)")


#Exercicio 14
print("Gerenciador de Combustível")
tanque = 500
while True:
    print("1 - Abastecer")
    print("2 - Retirar")
    print("3 - Sair")
    opcao = input("Escolha uma opção")
    if opcao == "1":
        valor = float(input("Quantidade a abastecer"))
        tanque += valor
        print(f"Tanque atual: {tanque}")
    elif opcao == "2":
        valor = float(input("Quantidade a retirar"))
        if valor > tanque:
            print("Quantidade indisponível")
        else:
            tanque -= valor
            print(f"Tanque atual {tanque}")
    elif opcao == "3":
        print("Encerrando o Sistema")
        break
    else:
        print("Opção Inválida")
        if tanque < 50:
            print("Reserva Critica")



#Exercicio 15
print("Relatório de Inspeção de Pneus")
contagem = 0
total = 5
for pneu in range(1,6):
    medida = float(input(f"Digite a medida do sulco do pneu {pneu} em mm"))
    if medida >= 1.6:
        contagem = contagem + 1 
        print("Pneu aprovado e adicionado a contagem :)")
    else:
        print("Pneu fora das medidas regulares não foi adicionado a contagem")
        pass
    porcentagem = (contagem / total) * 100
    print(f"Tiveram {contagem} pneus aprovados hoje com uma taxa de {porcentagem} % de conformidade")
    print("Encerrando inspeção de pneus")