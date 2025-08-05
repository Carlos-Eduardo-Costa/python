nome = str(input("digite seu nome: "))
idade = float(input("digite sua idade: "))
tem_carro = str(input("voce tem carro, s ou n?"))
tem_cnh = str(input("voce tem cnh, s ou n"))
if idade >=18:
 if tem_cnh == "s":
  if tem_carro == "s":
   print("voce pode dirigir")
  else:
   print("compre um veiculo")
 else:
  if tem_carro == "s":
   print("voce tem que tirar cnh")
  else:
   print("compre um veiculo e tire uma cnh")
else:
  print("voce é muito novo para dirigir")

