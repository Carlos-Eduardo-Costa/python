from datetime import datetime
nome_do_arquivo = "20250729\\controle_de_presença.txt"

#Funções

def data_hora():
    agora = datetime.now()
    return agora.strftime("%d/%m/%Y %H:%M:%S")

def exibir_menu():
    print("  "*10)
    print("=== Sistema de presença ===")
    print("[1] Registrar presença")
    print("[2] Ver lista de presença")
    print("[0] Sair")
    print("  "*10)

def registrar_presença():
 nome = str(input("Digite o nome do aluno: "))
 presenca = (f"{nome} - {data_hora()}\n")
 with open(nome_do_arquivo, "a") as arquivo:
    arquivo.write(presenca)
 print("  "*10)
 print("Presença registrada com sucesso em controle_de_presença.txt")
 menu = str(input("Quer registrar mais algum aluno (Sim/Não)? ")).upper()
 if menu == "SIM":
  registrar_presença()
 elif menu == "NÃO":
  print("OK!")
 else:
  print("Não entendi seu comando. Você voltará ao menu inicial")

    
def ver_lista_presença():
  with open(nome_do_arquivo, "r") as arquivo:
   conteudo = arquivo.read()
  print("A lista de presença atual é: ")
  print(conteudo)

#Código principal

print(" Bem vindo ao nosso sistema de controle de presença! ")
while True:
  exibir_menu()
  opcao = int(input("Escolha uma das opções: "))
  if opcao == 0:
   print("Ok! O programa irá finalizar")
   break
  
  elif opcao == 1:
   registrar_presença()

  elif opcao == 2: 
    ver_lista_presença()

  else:
    print("ERRO! Opção inválida!")
    print("--- tente novamente ---")
    print("  "*10)
