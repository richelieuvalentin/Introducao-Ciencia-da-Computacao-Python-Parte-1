"""
Calcula as raízes reais de
uma equação do 2º grau.
"""

# Importa o math para funções matemáticas
import math

def main():
    a = float(input("Digite o valor de a: "))
    b = float(input("Digite o valor de b: "))
    c = float(input("Digite o valor de c: "))
    imprime_raizes(a, b, c)

def discriminante(a, b, c):
    return (b ** 2) - (4 * a * c)

def imprime_raizes(a, b, c):
    delta = discriminante(a, b, c) # delta = discriminante()
    if delta > 0:
        x_1 = (- b + math.sqrt(delta)) / (2 * a)
        x_2 = (- b - math.sqrt(delta)) / (2 * a)
        print(f"As raízes da equação são {x_1} e {x_2}")

    elif delta == 0:# Delta igual a zero, uma raiz
        x = - b / (2 * a)
        print(f"A equação possuí apenas uma raiz real, {x}")

    else: # Delta menor que zero, sem raiz real
        print("Esta equação não possuí raiz real.")

if __name__ == "__main__":
    main()