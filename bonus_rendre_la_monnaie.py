monyR = int(input("Monnaie à rendre :"))
b50 = monyR // 50
monyR = monyR % 50
b20 = monyR // 20
monyR = monyR % 20
b10 = monyR // 10
monyR = monyR % 10
b5 = monyR // 5
monyR = monyR % 5
b2 = monyR // 2
monyR = monyR % 2
b1 = monyR 

print(f'Billets de 50 : {b50} \n Billets de 20 : {b20} \n Pièces de 10 : {b10} \n Pièces de 5 : {b5} \n Pièces de 2 : {b2} \n Pièces de 1 : {b1} \n')