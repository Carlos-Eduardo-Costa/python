print("BEM VINDO AO PROGRAMA DE NOTAS!")
n = 1
nome_do_arquivo = "20250729\\notas.txt"
with open(nome_do_arquivo, "w") as arquivo:
    arquivo.write("")
while True:
    nome = str(input(f"digite os nomes do {n}° alunos(digite sair para finalizar): ")).lower()
    if nome == "sair":
        break
    notas = float(input("digite as nota dos aluno: "))
    with open(nome_do_arquivo, "a") as arquivo:
        arquivo.write(f"{nome}\n{notas}\n")
    n += 1

