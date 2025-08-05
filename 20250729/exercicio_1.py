lista = []
n = 1
nome_do_arquivo = "20250729\\nomes.txt"
print("Olá! Bem vindo ao nosso programa!")
for nomes in range(3):
  nome= input(str(f"Digite o {n}° nome: "))
  with open(nome_do_arquivo, "a") as arquivo:
   arquivo.write(f"{nome}\n")
   lista.append(nome)
  n = n+1
print(lista)