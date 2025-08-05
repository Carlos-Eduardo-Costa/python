import math

def menu():
    print("\n=== MENU DE OPÇÕES ===")
    print("1 - Calcular Bhaskara")
    print("2 - Calcular área do quadrado")
    print("3 - Calcular volume do cubo")
    print("4 - Sair do programa")
    print("========================")

while True:
    menu()
    opcao = int(input("Escolha uma opção: "))

    if opcao == 1:
        print("\n--- BHASKARA ---")
        a = float(input("Digite o valor de a: "))
        b = float(input("Digite o valor de b: "))
        c = float(input("Digite o valor de c: "))

        delta = b**2 - 4*a*c

        if a == 0:
            print("O valor de 'a' não pode ser zero!")
        elif delta < 0:
            print("Não existem raízes reais.")
        else:
            x1 = (-b + math.sqrt(delta)) / (2*a)
            x2 = (-b - math.sqrt(delta)) / (2*a)
            print(f"Raízes: x1 = {x1:.2f}, x2 = {x2:.2f}")

    elif opcao == 2:
        print("\n--- ÁREA DO QUADRADO ---")
        lado = float(input("Digite o valor do lado: "))
        area = lado ** 2
        print(f"A área do quadrado é: {area:.2f}")

    elif opcao == 3:
        print("\n--- VOLUME DO CUBO ---")
        aresta = float(input("Digite o valor da aresta: "))
        volume = aresta ** 3
        print(f"O volume do cubo é: {volume:.2f}")

    elif opcao == 4:
        print("Saindo do programa...")
        break

    else:
        print("Opção inválida! Tente novamente.")
