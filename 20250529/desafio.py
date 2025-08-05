resposta_certa = "amapá clube, em 1944"
while True:
    resposta = str(input("quem foi o primeiro campeão do Campeonato Amapaense, e em que ano? "))
    resposta_mi = resposta.lower()
    if resposta_mi != resposta_certa:
        print("resposta errada")
    else:
        print("resposta correta!") 
        break   
