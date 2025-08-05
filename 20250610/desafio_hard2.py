acertos = 0
erros = 0
numero = int(input("Qual tabuada você quem treinar? "))

for contador in range(1, 11): 
    respostas = int(input(f"{numero} X {contador} :"))
    if respostas == numero*contador:
     print("CORRETO")
     acertos = acertos + 1
    else:
     print(f"QUE PENA, VOCÊ ERROU, O VALOR CORRETO É {numero*contador}")
     erros = erros + 1 
print(f"Total de acertos: {acertos}")
print(f"Total de erros: {erros}")