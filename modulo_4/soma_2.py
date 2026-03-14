# Programa que solicita ao usuário quantos números deseja somar, lê cada valor em um laço de repetição
# e ao final imprime a soma total dos valores digitados.

qtd_numeros = int(input("Digite a quantidade de números a ser somados: "))
contador = 0
soma = 0

while contador < qtd_numeros:
    valor = int(input("Digite um valor: "))
    soma += valor
    contador += 1

print(f"A soma dos valores digitados é {soma}")