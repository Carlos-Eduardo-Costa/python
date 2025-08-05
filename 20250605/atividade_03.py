nome = str(input("digite seu nome de usuario!: "))
senha = str(input(f"{nome} crie uma senha(somente letras)"))
while senha == nome:
 print("!!ERRO, SUA SENHA NÃO PODE SER IGUAL O NOME!!")
else:
 print("TA CERTINHO PATRÃO")