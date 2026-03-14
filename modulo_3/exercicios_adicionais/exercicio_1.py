# Exercício 01
"""
Receba 4 números na entrada, um de cada vez. Os dois primeiros devem corresponder, respectivamente,
às coordenadas x e y de um ponto em um plano cartesiano. Os dois últimos devem corresponder,
respectivamente, às coordenadas x e y de um outro ponto no mesmo plano.
Calcule a distância entre os dois pontos. Se a distância for maior ou igual a 10, imprima
longe
na saída. Caso o contrário, quando a distância for menor que 10, imprima
perto
"""
# Recebendo as coordenadas
ponto_A_x = float(input("Digite a coordenada x do ponto A: "))
ponto_A_y = float(input("Digite a coordenada y do ponto A: "))
ponto_B_x = float(input("Digite a coordenada x do ponto B: "))
ponto_B_y = float(input("Digite a coordenada y do ponto B: "))

# Calculando a distância
import math
distancia = math.sqrt((ponto_A_x - ponto_B_x)** 2 + (ponto_A_y - ponto_B_y)** 2)

# Verificando se é perto ou longe
if distancia >= 10:
    print("longe")
else:
    print("perto")

