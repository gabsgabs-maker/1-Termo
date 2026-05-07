#!. O laço 'for '(repetições determinadas)
#Use o 'for' quando você sabe exatamente quantas vezes algo deve acontecer (como ler sensores ou processar umas lista de peças).
#exemplo: relátorio de produção diária
#Imagine que você tem uma meta de produzir 5 lotes e quer numerar cada um:

#Exemplo 1 
# for lote in range(1, 6):
#     print(f"processando lote número {lote}...")
#     print("Qualidade verificada. [OK]")
#     print("Produção do dia finalizada!")

#Imagine que você queira atingir uma meta de produção de 5 carros e numera-los

# for carros in range(1, 6):
#     print(f"Produção de carros diárias {carros}...")

#Exemplo 2
#Contar até 4

# for i in range(5):
#     print(i)


#Exemplo 3
# pecas = ["Engrenagem", "Eixo", "Rolamento", "Parafuso", "Martelo"]
# tipospecas = ["Barra Dentada", "Porca do eixo", "Anel Externo", "Parafuso Phillips", "Martelo cabeça chata"]

# for item in pecas:
#     print(f"Item em estoque: {item}")
#     for tipos in tipospecas:
#         print(f"Minha lista de tipos de peças {tipospecas}")


#Exemplo 4
#Imagine a seguinte situação gostaria de ter um menu onde pudesse perguntar qual opção 





##Exercicio 1 
##1.Uma esteira processa 10 peças por ciclo.Crie um programa que use um for pra contar de 1 a 10 e, para cada número, imprima: "Peça n X processada com sucesso". No final, exiba "Ciclo de produção concluido".

# for ciclo in range(1,11):
#     print("Peça nº {ciclo} processado com sucesso...")
# print("Ciclo de produção concluído...")


#Exercicio 2
#Imagine a produção de frutas em uma feira, Desejo apresentar as frutas banana, manga, melancia, abacaxi. Com uma quantidade de 10 bananas , 5 mangas, 10 melancias e 13 abacaxis.

# for banana in range(1,11):
#     print(f" quantidade de bananas {banana} processando com sucesso...")
 
# for manga in range(1,6):
#     print(f" quantidade de mangas {manga} processando com sucesso...")

# for melancia in range(1,11):
#     print(f" quantidade de melancias {melancia} processando com sucesso...")
 
# for abacaxi in range(1,14):
#     print(f" quantidade de abacaxi {abacaxi} processando com sucesso...")


#Exercicio 3 
#montar uma tabuada inicialmente pode ser usado por um valor fixo e depois usar a pergunta

# numero = int(input("Digite o valor"))

# print(f"Tabuada do {numero}:")
# for i in range(1, 11):
#     resultado = numero * i
#     print(f"{numero} x {i} = {resultado}")


#2. O laço While (repetições indeterminadas)
#use o while quando você não sabe quando vai parar. Ele depende de uma condição(como um sensor de segurança ou um botão de emergência).
#Exemplo monitor de Temperatura (loop Infinito controlado)
#Repete enquanto a temperatura estiver segura.
#Início.

# temperatura = 25
# import time
# temperatura= 25
# while temperatura <= 40:
#     print (f"temperatyra atual: {temperatura} °C. Sistema Operando...")
#     time.sleep(2)
#     temperatura +- 3 #Simulando o aquecimento da maquina
#     print ("ALERTA! temperatura atindiu o limite.desligando o motor...")


#Exemplo:Menu de Interação
#!=Diferente

# opcao=""
''
# while opcao!="sair" and "SAIR":
#     opcao= input("Digite a leitura do sensor ou 'sair' para fechar: ").lower()
#     if opcao != "sair" and "SAIR":
#         print(f"Dado '{opcao}' registrado no banco de dados.")
#     print("Sistema encerrado.")

#and e or
#and comparações verdadeiras e iguais
#or comparações verdadeiras e não iguais


#Exercicio 4
#monitor de Pressão crítica (while)
#crie um simulador onde o usuario deve digitar a pressão atual de um compressor.
#Enquanto a pressão for menor que 100 PSI, o programa continua pedindo a nova leitura.
#Assim qe o usuario digitar um valor maior ou igual a 100, o loop para e exibe a mensagem:"ALERTA": Pressão crítica atingida desligando o sistema.

# pressao = int(input("Digite o valor da pressão"))
# while pressao<= 100:
#     print(f"temperatura atual: {pressao} °C Sistema operando...")
#     time.sleep(2)
#     print("ALERTA! temperatura atingiu o limite, desligando o motor...")