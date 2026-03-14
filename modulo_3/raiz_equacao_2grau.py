"""
Calcula as raízes reais de
uma equação do 2º grau.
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
    print(f"As raízes da equação são {x_1} e {x_2}")

elif delta == 0:# Delta igual a zero, uma raiz
    x = - b / (2 * a)
    print(f"A equação possuí apenas uma raiz real, {x}")

else: # Delta menor que zero, sem raiz real
    print("Esta equação não possuí raiz real.")
