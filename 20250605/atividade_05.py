quantidade_masc = 0
idade_masc = 0
genero_masc = 0

quantidade_fem = 0
idade_fem = 0
genero_fem = 0

for idade in range(1,6,1):
   idade = int(input("digite sua idade:"))
   genero = str(input("digite seu genero(masc/fem): ")).upper()
   if genero == "MASC":  
    idade_masc = idade_masc + idade
    quantidade_masc = quantidade_masc + 1
   else: 
    idade_fem = idade_fem + idade
    quantidade_fem = quantidade_fem + 1
media_grupo = (idade_fem + idade_masc)/5
media_fem  = idade_fem/quantidade_fem
media_masc = idade_masc/quantidade_masc
print(f" a quantidade de homens é {quantidade_masc}, e sua media de idade é {media_masc}")  
print(f"a quantidade de mulheres é {quantidade_fem}, e sua media de idade é  {media_fem}")
print(f" a idade media do grupo é {media_grupo}")

   
 