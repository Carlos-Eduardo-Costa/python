frutas = {}
numerodefruta = 1
for i in range(3):
    nome = input(f"Digite o nome da {numerodefruta}ª fruta: ")
    preco = float(input(f"Digite o preço por quilo da {nome}: R$ "))
    numerodefruta += 1
    frutas[nome] = preco

print("\nDicionário de frutas e preços por quilo:")
print(frutas)
