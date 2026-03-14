# Verifica se o número digitado possui dígitos adjacentes iguais.
numero = int(input("Digite um número para ser verificado: "))
adjacentes_iguais = False

while numero > 0:
    digito_atual = numero % 10
    proximo_digito = (numero // 10) % 10

    if digito_atual == proximo_digito:
        adjacentes_iguais = True

    numero = numero // 10

if adjacentes_iguais:
    print("O número possui dígitos adjacentes iguais.")
else:
    print("O número não possui dígitos adjacentes iguais.")