# Exercício 01
"""
Escreva um programa que receba um número natural n
na entrada e imprima n! (fatorial) na saída.
"""

n = int(input("Digite o valor de n: "))
fatorial = 1
while n >= 1:
    fatorial *= n
    n -= 1

print(fatorial)