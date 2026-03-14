# Lê números de cartões informados pelo usuário até encontrar o cartão procurado
# ou até que seja digitado 0, indicando o fim da busca.
meu_cartao = int(input("Digite o número do seu cartão de credito: "))

cartao_lido = 1
encontrei_meu_cartao = False

while cartao_lido != 0 and not encontrei_meu_cartao:
    cartao_lido = int(input("Digite o número do próximo cartão de crédito: "))
    if cartao_lido == meu_cartao:
        encontrei_meu_cartao = True

if encontrei_meu_cartao:
    print("Eba!!! Encontrei meu cartão de crédito")
else:
    print("Xii!! Meu cartão de crédito não está na lista.")