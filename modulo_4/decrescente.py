# Verifica se uma sequência de números informada pelo usuário está em ordem decrescente.
# A leitura termina quando o usuário digita 0 ou quando a sequência deixa de ser decrescente.

decrescente = True
anterior = int(input("Digite o primeiro número da sequência: "))
valor = 1

while valor != 0 and decrescente:
    valor = int(input("Digite o próximo da sequência: "))
    if valor > anterior:
        decrescente = False
    anterior = valor
if decrescente:
    print("A sequência está em ordem decrescente")
else:
    print("A sequência não está em ordem decrescente")