# Programa que lê o tempo de jogo (em minutos) e exibe mensagens diferentes dependendo se o jogo
# ainda está dentro do tempo regulamentar (até 90 min) ou se já passou de 90 min.

tempo_de_jogo = int(input("Digite o tempo de jogo: "))

if tempo_de_jogo <= 90:
    print("Ainda tem jogo pela frente!")
    print("Que bom, eu adoro futebol!")
else:
    print("Putz, tá acabando o jogo")
    print("Apita logo juiz!!!")