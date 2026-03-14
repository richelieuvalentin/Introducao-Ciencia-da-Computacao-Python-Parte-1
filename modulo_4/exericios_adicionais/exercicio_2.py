# Exercício 02
"""
Escreva um programa que receba um número inteiro na entrada
e verifique se o número recebido possui ao menos um dígito
com um dígito adjacente igual a ele.
Caso exista, imprima "sim"; se não existir, imprima "não".
"""

numero = int(input("Digite um número para ser verificado: "))
adjacentes_iguais = False

while numero > 0:
    digito_atual = numero % 10
    proximo_digito = (numero // 10) % 10

    if digito_atual == proximo_digito:
        adjacentes_iguais = True

    numero = numero // 10

if adjacentes_iguais:
    print("sim")
else:
    print("não")