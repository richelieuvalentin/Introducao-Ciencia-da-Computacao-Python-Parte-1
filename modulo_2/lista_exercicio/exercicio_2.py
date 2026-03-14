# Exercício 02
"""
Faça um programa em Python que receba quatro notas, calcule e imprima a média aritmética.
 Observe o exemplo abaixo:

Exemplo:

Entrada de Dados:

Digite a primeira nota: 4

Digite a segunda nota: 5

Digite a terceira nota: 6

Digite a quarta nota: 7

Saída de Dados:

A média aritmética é 5.5
"""
# Entrada de Dados
nota_1 = float(input("Digite a primeira nota: "))
nota_2 = float(input("Digite a segunda nota: "))
nota_3 = float(input("Digite a terceira nota: "))
nota_4 = float(input("Digite a quarta nota: "))

# Processamento
media = (nota_1 + nota_2 + nota_3 + nota_4)/4

# Saída
print(f"A média aritmética é {media}")


