# NOME ARQUIVO
nome_do_arquivo ="20250729\\exemplo.txt"

with open(nome_do_arquivo, "w") as arquivo:
# ESCREVENDO NO ARQUIVO
 arquivo.write("hello,SESI!\n")
 arquivo.write("segunda linha de texto.\n")

#ADICIONANDO A UM ARQUIVO
with open(nome_do_arquivo,"a") as arquivo:
 arquivo.write("linha adicionada ao final do arquivo.\n")

#ABRINDO O ARQUIVO COMO SOMENTE LEITURA
with open(nome_do_arquivo,"r") as arquivo:
 #lendo o conteudo do arquivo
 conteudo = arquivo.read()
#IMPRIMINDO ARQUIVO
print(conteudo)