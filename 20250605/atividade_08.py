maior = 0
menor = 999999
valores_media = 0
for contador in range(1, 7):
    valores = int(input("Digite um valor inteiro: "))
    if valores > maior:
        maior = valores
    if valores < menor:
        menor = valores
    valores_media = valores_media + valores
print(f"O maior valor é {maior}")
print(f"O menor valor é {menor}")
media = valores_media/7
print(f"A média dos valores é {media:.2f}")
