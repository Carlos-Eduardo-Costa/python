nome = str(input("escreva seu nome: "))
nota = float(input("digite sua nota: "))
if nota == 10:
    print(f"boa {nome} sua nota é exelente")
elif nota >= 9:
    print(f"parabens {nome} sua nota é bom")
elif nota >= 7:
    print(f" {nome} a sua nota é satisfatorio") 
elif nota >= 5:
    print(f"sua nota esta ruim {nome}")
else:
    print(f"{nome} sua nota esta pessima")


               