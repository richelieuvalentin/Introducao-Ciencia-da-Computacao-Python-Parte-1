# Exercício 03
"""
Escreva um programa que receba um número inteiro na entrada,
calcule e imprima a soma dos dígitos deste número na saída
"""
numero = int(input("Digite um número inteiro: "))
soma_digitos = 0
while numero > 0:
    soma_digitos += numero % 10
    numero //= 10
print(soma_digitos)