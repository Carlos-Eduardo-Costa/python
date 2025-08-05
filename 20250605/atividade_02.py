frase = str(input("escreva uma frase: ")).lower()
texto = "o numero de vogais dessa frase é : "
quantidade = 0 
for letra in frase:
    if letra in "aeiou":
     quantidade = quantidade + 1
texto = texto + str(quantidade)
print(f"{texto}")