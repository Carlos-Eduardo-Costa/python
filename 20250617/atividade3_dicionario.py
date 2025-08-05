alunos = {}

for i in range(3):
    nome = input(f"Digite o nome do {i+1}º aluno: ")
    nota = float(input(f"Digite a nota do {nome}: "))
    alunos[nome] = nota

print("\nNotas dos alunos:")
soma_notas = 0
for nome, nota in alunos.items():
    print(f"{nome}: {nota}")
    soma_notas += nota

media = soma_notas / len(alunos)
print(f"\nMédia da turma: {media:.2f}")
