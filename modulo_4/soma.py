# Programa que lê uma sequência de números inteiros digitados pelo usuário até que seja informado 0.
# Enquanto o valor digitado for diferente de zero, ele acumula a soma; ao final, imprime o total.

print("Digite uma sequência terminada por zero.")

soma = 0
valor = 1
while valor != 0:
    valor = int(input("Digite um valor: "))
    soma = soma + valor

print(f"A soma dos valores digitados é {soma}")