#1
ano=int(input('Digite o  ano de nascimento:'))
ano_atual=int(input('Digite o ano atual:'))
idade=ano_atual-ano
if (idade >= 18):
    nome=input('Digite o nome da pessoa:')
    print(nome, 'sua entrada foi permitida.')
else:
    print('Sua entrada não é permitida.')

#2
altura = float(input("Digite a altura: "))
sexo = int(input("Digite o sexo (1-feminino / 2-masculino): "))

if sexo == 1:
    peso_ideal = (62.1 * altura) - 44.7
    print("Peso ideal:", round(peso_ideal, 2), "kg")

if sexo == 2:
    peso_ideal = (72.7 * altura) - 58
    print("Peso ideal:", round(peso_ideal, 2), "kg")

#3 
lado=float(input('Digite o valor de um poligono regular:'))
medida=float(input('Digite a medida em cm:'))

































num=1
soma=0
cont=0
while(num!=0):
      num=float(input('digite valor:'))
      soma=soma+num
      cont=cont+1
      
print(f'A quantidade de numeros: {cont}, e Media: {soma/cont}')
