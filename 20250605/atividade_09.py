qnt_normal=0
qnt_febril = 0
qnt_febre = 0
qnt_alta = 0
temperatura_normal = 0
temperatura_febril = 0
temperatura_febre = 0
temperatura_alta = 0
media_normal = 0
media_febril = 0
media_febre = 0
media_alta = 0
media_geral = 0

print("bem vindo!")
while True:
 temperatura = float(input("digite sua temperatura(digite 0 para sair): "))
 if temperatura == 0:
     break 
 if temperatura <= 37.2:
  print("sua temperatura normal")
  qnt_normal = qnt_normal + 1
  temperatura_normal = qnt_normal+ temperatura
 if temperatura >= 37.3 and temperatura <=38:
  print("voce esta em estado febril!")
  qnt_febril= qnt_febril + 1
  temperatura_febril = temperatura_febril+ temperatura
 if temperatura >= 38.1 and temperatura <=39:
  print("voce esta com febre!")
  qnt_febre = qnt_febre + 1
  temperatura_febre= temperatura_febre + temperatura
 else:
  print("voce esta com febre alta, procure ajuda!")
  qnt_alta = qnt_alta + 1
  temperatura_alta = temperatura_alta + temperatura

if qnt_normal > 0:
 media_normal = temperatura_normal/qnt_normal

if qnt_febril > 0:
 media_febril = temperatura_febril/qnt_febril

if qnt_febre > 0:
 media_febre = temperatura_febre/qnt_febre

if qnt_alta > 0:
 media_alta = temperatura_alta/qnt_alta

media_geral = (temperatura_normal+temperatura_febril+temperatura_febre+temperatura_alta)/(qnt_normal+qnt_febril+qnt_alta+qnt_febre)

print(f"A quantidade de pessoas com temperatura normal é: {qnt_normal}")
print(f"A quantidade de pessoas com estado febril é: {qnt_febril}")
print(f"A quantidade de pessoas com febre é: {qnt_febre}")
print(f"A quantidade de pessoas com febre alta é: {qnt_alta}")
print(f" A média das temperaturas de pessoas com temperatura normal é: {media_normal}")
print(f" A média das temperaturas de pessoas com estado febril é: {media_febril}")
print(f" A média das temperaturas de pessoas com febre é: {media_febre}")
print(f" A média das temperaturas de pessoas com febre alta é: {media_alta}")
print(f" A média geral das temperaturas é: {media_geral}           ")