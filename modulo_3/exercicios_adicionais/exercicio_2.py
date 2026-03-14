# Exercício 02
"""
Escreva um programa que calcula as raízes de uma equação do segundo grau.
O programa deve receber os parâmetros a, b e c, respectivamente,
e imprimir o resultado na saída da seguinte maneira:
Quando não houver raízes reais imprima:
esta equação não possui raízes reais
Quando houver apenas uma raiz (ou seja, uma raiz com multiplicidade 2) imprima:
a raiz desta equação é X
ou
a raiz dupla desta equação é X
Quando houver duas raízes reais imprima:
as raízes da equação são X e Y
onde X e Y são os valor das raízes.
Além disso, no caso de existirem 2 raízes reais distintas,
elas devem ser impressas em ordem crescente.
"""
# Importa o math para funções matemáticas
import math

# Ler os valores de a, b e c
a = float(input("Digite o valor de a: "))
b = float(input("Digite o valor de b: "))
c = float(input("Digite o valor de c: "))

# Calcula o discriminante delta
delta = (b ** 2) - (4 * a * c)

# Determina as raízes
if delta > 0:# Delta maior que zero, duas raízes
    x_1 = (- b + math.sqrt(delta)) / (2 * a)
    x_2 = (- b - math.sqrt(delta)) / (2 * a)

    # Imprimindo em ordem crescente
    if x_1 < x_2:
        print(f"as raízes da equação {x_1} e {x_2}")
    else:
        print(f"as raízes da equação {x_2} e {x_1}")

elif delta == 0:# Delta igual a zero, uma raiz
    x = - b / (2 * a)
    print(f"a raiz dupla desta equação é {x}")

else: # Delta menor que zero, sem raiz real
    print("esta equação não possui raízes reais")