# Programa que pede o tamanho de uma sequência, lê essa quantidade de números inteiros e calcula
# o produto (multiplicação acumulada) de todos os valores digitados, imprimindo o resultado ao final.

qtd_numeros = int(input("Digite o tamanho da sequência: "))
contador = 0
produto = 1

while contador < qtd_numeros:
    valor = int(input("Digite um valor: "))
    produto *= valor
    contador += 1

print(f"O produto dos valores digitados é {produto}")