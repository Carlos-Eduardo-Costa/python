lista =[]
lista2 = []
lista3 = []
while True:
    numeros = float(input("Digite um número (digite 0 para encerrar): "))
    if numeros == 0:
        break 
    else:
        lista.append(numeros)
        lista.sort()

for i in lista:
    if i % 2 == 0:
     lista2.append(i)
     lista2.sort()
    else:
     lista3.append(i)
     lista3.sort()

print(f"Lista de todos os numeros: {lista}")
print(f"Lista dos números pares: {lista2}")
print(f"Lista dos números impares: {lista3}")