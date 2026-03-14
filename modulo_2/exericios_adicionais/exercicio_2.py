# Exercício 02
"""
Reescreva o programa contaSegundos para imprimir também a quantidade de dias, ou seja,
faça um programa em Python que, dada a quantidade de segundos,
"quebre" esse valor em dias, horas, minutos e segundos.
A saída deve estar no formato: a dias, b horas, c minutos e d segundos.
"""
segundos_str = input("Por favor, entre com o número de segundos que deseja converter: ")
total_segs = int(segundos_str)

dias = total_segs // 86400
resto = total_segs % 86400

horas = resto // 3600
resto = resto % 3600

minutos = resto // 60
segundos = resto % 60

print(dias, "dias,", horas, "horas,", minutos, "minutos e", segundos, "segundos.")