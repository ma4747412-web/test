num=1
soma=0
cont=-1
while(num!=0):
      num=float(input('digite valor:'))
      if num < 0: 
        print('Valor negativo, tente novamente.')
      else:
       soma=soma+num
       cont=cont+1   
print(f'A quantidade de numeros: {cont}, e Media: {soma/cont}')

