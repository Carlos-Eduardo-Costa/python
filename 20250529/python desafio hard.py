print("ola, voce acaba de acessar o melhor progama do mundo!")
nome = str(input("qual seu nome meu querido/a?: "))
altura = float(input(f"{nome},qual a altura do seu reservatorio?: "))
largura = float(input(f"{nome},qual a largura?: "))
comprimento = float(input(f"{nome}, qual é o comprimento?: "))
cons_diario = float(input(f"{nome}, qual seu consumo diario?: "))

capacidade_cm = altura*largura*comprimento
capacidade_litos = capacidade_cm/1000

print(f"{nome}, a capacidade do seu reservatorio é {capacidade_litos:.2f} litros")

autonomia = capacidade_litos/cons_diario

print(f"{nome}, a autonomia do seu reservatorio é {autonomia:.0f} dias")

if autonomia < 2:
    print(f"{nome}, seu consumo esta muito elevado, vamos dar uma repensada nesse consumo ai!")
elif autonomia >= 2 and autonomia <= 7:
    print(f"{nome}, seu consumo esta moderado, ta bom mais pode melhorar!")
else:
    print(f"{nome}, seu consumo esta reduzido, muito bem!")    
