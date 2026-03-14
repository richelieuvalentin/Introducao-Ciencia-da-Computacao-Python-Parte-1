# Exercício 02
"""
Receba um número inteiro positivo na entrada e imprima os
n primeiros números ímpares naturais.
Para a saída, siga o formato do exemplo abaixo.
Digite o valor de n: 5
1
3
5
7
9
"""
n = int(input("Digite o valor de n: "))

impar = 0
while n > 0:
    if impar % 2 != 0:
        print(impar)
        n -= 1
    impar += 1