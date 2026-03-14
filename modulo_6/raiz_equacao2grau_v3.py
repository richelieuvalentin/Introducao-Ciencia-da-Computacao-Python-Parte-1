# Programa para calcular as raízes reais de uma equação do 2 grau

# Importa o math para funções matemáticas
import math

def main():
    """
       Lê os coeficientes a, b e c de uma equação do segundo grau
       e chama a função responsável por calcular e imprimir as raízes.
       """
    a = float(input("Digite o valor de a: "))
    b = float(input("Digite o valor de b: "))
    c = float(input("Digite o valor de c: "))
    imprime_raizes(a, b, c)

def discriminante(a, b, c):
    """
        Calcula o discriminante (delta) da equação do segundo grau.

        Args:
            a (float): Coeficiente do termo quadrático.
            b (float): Coeficiente do termo linear.
            c (float): Termo independente.

        Returns:
            float: Valor do discriminante da equação.
        """
    return (b ** 2) - (4 * a * c)

def imprime_raizes(a, b, c):
    """
        Calcula e imprime as raízes reais da equação do segundo grau
        com base no valor do discriminante.

        Args:
            a (float): Coeficiente do termo quadrático.
            b (float): Coeficiente do termo linear.
            c (float): Termo independente.
        """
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