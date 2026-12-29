salario = float(input('Quanto você ganha? R$').replace(',','.').replace('.',''))
Moradia = float(input('Quanto você gastou com as contas de casa? R$').replace(',','.').replace('.',''))
pormoradia = (Moradia / salario) * 100
print('Você gastou com a casa R${:.2f}, a porcentagem disso é {:.2f}%'.format(Moradia,pormoradia))