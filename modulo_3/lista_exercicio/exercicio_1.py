# Exercício 01
"""
Receba um número inteiro na entrada e imprima
 par
quando o número for par ou
ímpar
quando o número for ímpar.
"""
numero = int(input("Digite um número inteiro: "))

if numero % 2 == 0:
    print("Par")
else:
    print("Impar")