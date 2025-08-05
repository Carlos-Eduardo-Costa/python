lista = []
lista2 =[]
while True:
    nomes = str(input("Digite um nome (digite 0 para encerrar): "))
    if nomes!= "0":
        lista.append(nomes)
    if nomes== "0":
        break
print("                                 ")
print("Agora vamos fazer o sorteio...")

while len(lista):
    for nomes in range(len(lista)):
     import random
     sorteado = random.choice(lista)
     lista2.append(sorteado)
     lista.remove(sorteado)
    print("                                             ")
    print("---------------Lista dos sorteados------------------")
    print("A lista dos sorteados é:{}".format(lista2))
    print("                                             ")
    print("------------------Lista original---------------------")
    print("A nova lista original é: {}".format(lista)) 
