qnt_normal = 0
qnt_febril = 0
qnt_febre = 0
qnt_alta = 0

temperatura_normal = 0
temperatura_febril = 0
temperatura_febre = 0
temperatura_alta = 0

print("Bem vindo!")

while True:
    temperatura = float(input("Digite sua temperatura (digite 0 para sair): "))
    if temperatura == 0:
        break

    if temperatura <= 37.2:
        print("Sua temperatura está normal.")
        qnt_normal += 1
        temperatura_normal += temperatura
    elif 37.3 <= temperatura <= 38.0:
        print("Você está em estado febril!")
        qnt_febril += 1
        temperatura_febril += temperatura
    elif 38.1 <= temperatura <= 39.0:
        print("Você está com febre!")
        qnt_febre += 1
        temperatura_febre += temperatura
    else:
        print("Você está com febre alta, procure ajuda!")
        qnt_alta += 1
        temperatura_alta += temperatura


if qnt_normal > 0:
    media_normal = temperatura_normal / qnt_normal
else:
    media_normal = 0

if qnt_febril > 0:
    media_febril = temperatura_febril / qnt_febril
else:
    media_febril = 0

if qnt_febre > 0:
    media_febre = temperatura_febre / qnt_febre
else:
    media_febre = 0

if qnt_alta > 0:
    media_alta = temperatura_alta / qnt_alta
else:
    media_alta = 0

total_pessoas = qnt_normal + qnt_febril + qnt_febre + qnt_alta
if total_pessoas > 0:
    media_geral = (temperatura_normal + temperatura_febril + temperatura_febre + temperatura_alta) / total_pessoas
else:
    media_geral = 0

print(f"\nQuantidade de pessoas com temperatura normal: {qnt_normal}")
print(f"Quantidade de pessoas em estado febril: {qnt_febril}")
print(f"Quantidade de pessoas com febre: {qnt_febre}")
print(f"Quantidade de pessoas com febre alta: {qnt_alta}\n")

print(f"Média das temperaturas normais: {media_normal:.2f}")
print(f"Média das temperaturas febris: {media_febril:.2f}")
print(f"Média das temperaturas com febre: {media_febre:.2f}")
print(f"Média das temperaturas com febre alta: {media_alta:.2f}")
print(f"Média geral das temperaturas: {media_geral:.2f}")
