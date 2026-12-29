#Categorias
salario = float(input('Quanto você ganha? R$').replace(',','.'))
meta = float(input('Qual é a porcentagem que você quer guarda esse mês? ').replace('%',''))
Moradia = float(input('Quanto você gastou com as contas de casa? R$').replace(',','.'))
Alimentação = float(input('Quanto você gastou com sua alimentação? R$').replace(',','.'))
Extras = float(input('Quanto você gastou extra? R$').replace(',','.'))
Guardou = float(input('Quanto você guardou? R$').replace(',','.'))

#Soma
total = Moradia+Alimentação+Extras+Guardou
pormoradia = (Moradia / salario) * 100
poralimentação = (Alimentação / salario) * 100
porextras = (Extras / salario) * 100
porguardou = (Guardou / salario) * 100

#Resultado
print('Total gastou foi R${:.2f}\nVocê gastou com a casa R${:.2f} e a porcentagem disso é {:.2f}%\n'.format(total,Moradia,pormoradia))