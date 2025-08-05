lista = []
lista2 = []
lista3 = []
while True:
    numeros = float(input("Digite um número (digite 0 para encerrar): "))
    if numeros == 0:
        break 
    if numeros != 0:
        lista.append(numeros)
        lista.sort()

for numeros in lista:
  qnt = lista.count(numeros)
  if qnt == 1:
    lista2.append(numeros)
    lista2.sort()
  else: 
    lista3.append(numeros)
    lista3.sort()
    
print(f" A lista de números é: {lista}")
print(f" A lista de números que não se repetem é: {lista2}")
print(f" A lista de números que se repetem é: {lista3}")

