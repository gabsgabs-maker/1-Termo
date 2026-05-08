#REQUISITOS
#Funcionais: Deve ter um contador de vagas, Limite de 500 vagas, Tipo de acesso Ticktet verificando se há vagas comuns disponiveis, imprimir o ticktet tendo hora de entrada, Tabela com valor e a cancela so abre se o tickte constar como "pago"

#Não funcionais:Entrada Via TAG (Verificar se esta ativa), Ter variedades de pagamentos, Desconto para clientes com a TAG, Taxa de perca de ticktet e Vagas especiais para quem possui TAG

while True:
    vaga_ticket = 500
    vaga_tag= 50
    print("Seja bem-vindo ao shopping")
    print("Selecione sua vaga")
    print("Opção 1 = ticket")
    print("Opção 2 = tag")
    opcao = input("Opção: ")
    if opcao == "1":
    
        print("Você escolheu a opção ticket.")
        vaga_ticket = -1
        print("Verificando se há vagas não ocupadas...")
        entrada = float(input("Digite a hora da entrada: "))
        saida = float(input("Digite o horário de saída: "))
        print("Calculando o tempo de saída...")
        print("Seu ticket está sendo imprimido....")
        tempo = saida - entrada
        valor = 15
        resposta = input("Você pagou? (sim/nao): ")
        if resposta == "nao":
            print("Pagamento não realizado! Volte ao totem e pague novamente! \n Se houver perda do ticket será cobrado uma dívida de R$50.00")
        elif resposta == "sim":
            print("Pagamento foi confirmado!")
            if tempo <= 0.15:
                print("Você ficou somente 15 minutos, então não há custo nenhum")
            elif tempo <= 3:
                print("Você pagará R$ 15,00")
            elif tempo >3:
                valor_adicional = 3
                valor_total = ((tempo-3)*valor_adicional) + valor
                print("Você ira pagar:", valor_total)
            print("Tenha um bom passeio!!")
    elif opcao == "2":
        vaga_tag = -1
        print("Você escolheu a opção Tag.")
        print("Liberando cancela...")
        print("O valor vai ser descontado em seu cartão")
        print("Obrigado, Volte sempre!")



   