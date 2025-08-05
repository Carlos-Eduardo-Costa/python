import math

# 1. SOMA
def soma(n1, n2):
    return n1 + n2

# 2. SUBTRAÇÃO
def subtracao(n1, n2):
    return n1 - n2

# 3. MULTIPLICAÇÃO
def multiplicacao(n1, n2):
    return n1 * n2

# 4. DIVISÃO
def divisao(n1, n2):
    if n2 == 0:
        return 'Erro: divisão por zero'
    return n1 / n2

# 5. RESTO DA DIVISÃO
def resto_divisao(n1, n2):
    if n2 == 0:
        return 'Erro: divisão por zero'
    return n1 % n2

# 6. VALOR INTEIRO DA DIVISÃO
def divisao_inteira(n1, n2):
    if n2 == 0:
        return 'Erro: divisão por zero'
    return n1 // n2

# 7. RAIZ QUADRADA
def raiz_quadrada(n1):
    if n1 < 0:
        return 'Erro: número negativo não tem raiz real'
    return math.sqrt(n1)

# 8. EXPONENCIAL
def exponencial(n1, n2):
    return n1 ** n2

# CÓDIGO PRINCIPAL
print('Bem-vindo à calculadora')

num1 = float(input('Digite o primeiro número: '))
num2 = float(input('Digite o segundo número: '))
print('''Operações disponíveis:
1 - Soma
2 - Subtração
3 - Multiplicação
4 - Divisão
5 - Resto da divisão
6 - Valor inteiro da divisão
7 - Raiz quadrada do primeiro número
8 - Exponenciação (num1 elevado a num2)
''')
op = int(input('Escolha uma operação (1 a 8): '))

if op == 1:
    print(f'Resultado: {soma(num1, num2)}')
elif op == 2:
    print(f'Resultado: {subtracao(num1, num2)}')
elif op == 3:
    print(f'Resultado: {multiplicacao(num1, num2)}')
elif op == 4:
    print(f'Resultado: {divisao(num1, num2)}')
elif op == 5:
    print(f'Resultado: {resto_divisao(num1, num2)}')
elif op == 6:
    print(f'Resultado: {divisao_inteira(num1, num2)}')
elif op == 7:
    print(f'Raiz quadrada de {num1} = {raiz_quadrada(num1)}')
elif op == 8:
    print(f'{num1} elevado a {num2} = {exponencial(num1, num2)}')
else:
    print('Operação inválida!')
