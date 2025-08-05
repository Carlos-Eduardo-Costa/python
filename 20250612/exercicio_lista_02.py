lista =[]
palavras = 0
while True:
    palavras = str(input("digite uma palavra qualquer(digite 0 para sair): ")).lower()
    if palavras != "0":
        lista.append(palavras)
    if palavras == "0":
     palavra_pacont = str(input("qual a palavra que vc quer contar: ")).lower()
     qnt = lista.count(palavra_pacont)
     break
print(f"a palvra {palavra_pacont} aparece {qnt} vezes na lista")