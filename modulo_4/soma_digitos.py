# Programa que lê um número inteiro e calcula a soma de seus dígitos.
# Ele extrai o último dígito com o operador % 10, remove esse dígito com // 10,
# acumula a soma e repete até o número chegar a zero; ao final, imprime o resultado.

numero = int(input("Digite um número inteiro: "))
soma = 0

while numero > 0:
    digito = numero % 10
    numero = numero // 10
    soma += digito

print(soma)