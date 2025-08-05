maior = 0
menor = 9999
lista = []
soma = 0
multiplicação = 1
while True:
    numeros = int(input("digite um numero qualquer(digite 0 para sair): "))
    if numeros == 0:
        break
    if numeros != 0:
        lista.append(numeros)
        soma = soma + numeros
        multiplicação = multiplicação*numeros
    if numeros > maior:
        maior = numeros
    if numeros < menor:
        menor = numeros
print("-----------------------lista-------------------------------")
print(f"os numeros digitados são:{lista}")
print("                                                           ")
print("-----------------------soma--------------------------------")
print(f"a soma dos numeros é: {soma}")
print("                                                           ")
print("--------------------multiplicação--------------------------")
print(f"a multiplicação de todos o numeros é: {multiplicação}")
print("                                                           ")
print("--------------------maior----menor-------------------------")
print(f"o maior numero da lista é {maior}")
print(f"o menor numero da lista é {menor}")
print("                                                           ")
print("-----------------------------------------------------------")