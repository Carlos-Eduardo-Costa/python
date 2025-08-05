nome_do_arquivo = "20250729\\nomes.txt"
nome_do_arquivo_2 = "20250729\\copia.txt"
print("lendo o arquivo...")
with open(nome_do_arquivo,"r") as arquivo:
    conteudo = arquivo.read()
print("copiando...")
with open(nome_do_arquivo_2,"w") as arquivo:
    arquivo.write(conteudo)
print("conteudo copiado com sucesso!")