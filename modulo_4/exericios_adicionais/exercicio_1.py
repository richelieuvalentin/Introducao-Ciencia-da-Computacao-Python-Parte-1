"""
Escreva um programa que receba um número inteiro positivo na entrada
e verifique se é primo. Se o número for primo, imprima "primo".
Caso contrário, imprima "não primo".
"""
numero = int(input("Digite um número inteiro positivo: "))
divisor = 2
primo = True

if numero < 2:
    primo = False

while divisor < numero and primo:
    # testa o resto da divisão
    if numero % divisor == 0:
        primo = False
        divisor += 1

if primo:
    print("primo")
else:
    print("não primo")