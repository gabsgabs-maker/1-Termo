#REQUISITOS
# Funcionais: Deve ter um contador de vagas, Limite de 500 vagas, Tipo de acesso Ticktet verificando se há vagas comuns disponiveis, imprimir o ticktet tendo hora de entrada, Tabela com valor e a cancela so abre se o tickte constar como "pago"

#Não funcionais:Entrada Via TAG (Verificar se esta ativa), Ter variedades de pagamentos, Desconto para clientes com a TAG, Taxa de perca de ticktet e Vagas especiais para quem possui TAG
vaga_livre = 500
print("seja bem vindo ao shopping center")
print("selecione sua vaga")
print("opção 1 = venho sem reserva")
print("opção 2 = vaga_sem_reserva")

opção = (input("Opção:"))
import math
if opção == "1":
    print("Você escolheu vaga sem reserva.")
    vaga_sem_reserva= -1
    print("Verificando se a vagas disponiveis..")
    entrada = int(input("Digite a hora da entrada!"))
    print("Imprimindo o seu ticket")
    print("Ticket imprimido, bom passeio!")
    saida= int(input("Digite o horario da saida:"))
    print("pagamento realizado com sucesso!")
    print("Volte sempre")

elif opção == "2":
    print("Você escolheu vaga com reserva.")
    print("Sua vaga esta reservada")
    entrada_vip = int(input("dígite o horario de entrada!:"))
    input("tenha um bom passeio!")
    print("dígite o valor de saída:")
    saída_vip = int(input("Dígite o horario de saída:"))
    print("Calculando o tempo de saída...")
    print("Volte sempre")
else:
    print("Opção inválida.")
   



