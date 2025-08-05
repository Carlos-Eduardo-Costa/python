caracter_digitado = str(input("digite um caracter: "))
digito_ma = caracter_digitado.upper()
if digito_ma in["A","E","I","O","U"]:
    print("voce digitou uma vogal")
elif digito_ma in ["B","C","D","F","G","H","J","K","L","L","M","N","P","Q","R","T","V","W","X","Y","Z"]:
    print("voce digitou uma consoante")
else:
    print("voce digitou um simbolo!")    