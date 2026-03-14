# Programa que converte uma temperatura de Fahrenheit para Celsius usando a fórmula:
"""
c / 5 = (f - 32) / 9
"""

temp_fahrenheit = float(input("Digite a temperatura em fahrenheit: "))
temp_celsius = (temp_fahrenheit - 32) * 5 / 9

print(f"A temperatura em celsius é {temp_celsius}")