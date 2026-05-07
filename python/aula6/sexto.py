#Lista de temperaturas lidas pelo sensor por minuto
# leituras = [70, 75, 82, 98, 110, 85, 80]

# for temp in leituras:
#     if temp > 100:
#         print(f"CRÍTICO: {temp}°C detectado! Acionando parada de emergência.")
#         break #O loop para aqui e NÂO lê os proximos valores (85 e 80)
#     print(f"Temperatura está em {temp}°C. Operação normal.")

# print("Sistema desligado. Aguardando manutenção.")


# #Cenário 2
# #Adicionar uma outra condição para temperatura abaixo de 50 e quando chegar até 10 parar.

# Leituras = [70,75,82,98,110,85,80]
# baixos = [50,55,52,30,20,15,10]
# for temp in Leituras:
#     if temp > 100:
#         print(f"CRITICO: {temp} °C detectado! Adicionando parada de emergencia.")
#         break # o loop para aqui e não le os proximos valores (85 e 80)
# for temp in baixos:
#     print(f"temperatura esta em {temp} °C. Operando normal.")
#     if temp < 10:
#         print(f"CRITICO: {temp} °C detectado! Adicionando parada de emergencia.")
#         break
#     else:
#         print(f"temperatura esta em {temp} °C. Operação com valores baixo.")
# print("Chegar o sistema. Aguardando manuntenção.")



# materiais = ["metal", "metal", "plastico", "metal", "vidro", "metal"]
# for peca in materiais:
#     if peca !="metal":
#         print(f"Aviso: Peça de {peca} detectada. Desviando para descarte...")
#         continue #Pule o restante do código abaixo e vai para a próxima peça
#     #Este código só roda se a peça for de metal
#     print(f"Processando peça de {peca}. Furando e polindo...")

# print("Fim do lote de produção")

# #Exercicio 1
# #Tente criar um código que conte de 1 a 10, mas use o continue para não imprimir o número 5 (Simulando uma falha de sensor específica no item 5).

# from time import sleep 
# for num in range(1,11):
#     if num == 5:
#         print(f"Falha ao imprimir o nº {num}")
#         sleep(1.8)
#         continue
#     print(f"Listando números {num}")
#     sleep(2)
#     print("Fim!")

 #exercicio 2
#Simule um semafaro com parada para cada cor. determine um tempo que deseja para que quando mudar para tal cor ele represente uma pausa.


from time import sleep 
for i in range(1,11):
    sleep(0.5)
    print("Verde")
print("Siga em frente")

from time import sleep 
for i in range(1,11):
    sleep(0.5)
    print("Amarelo")
print("Cuidado")

from time import sleep 
for i in range(1,11):
    sleep(0.5)
    print("Vermelho")
print("Pare")



#Exercicio 3- soma de cargas de energia (for)
#Uma fábrica tem 5 máquinas. Peça ao usuario (via input dentro do loop) o consumo em kwh de cada uma das máquinas. Ao final do loop, o programa deve exibir o consumo total da fábrica.

total = 0
for i in range(1, 6):
    consumo = float(input(f"Digite o consumo da máquina {i} em kwh: "))
    total += consumo

print(f"Consumo total das máquinas: {total} kwh")

#Exercicio 4

medidas = [50.1, 49.8, 52.0, 48.5]
for pecas in medidas:
    if pecas > 50:
        print(f"Peça {pecas} Aprovada..:")
    else:
        print(f"Peça {pecas} Rejeitada")