article = input("le nome de article :")
prix = float(input("le prix :"))
quantite = int(input("la quantite :"))
remise = float(input("denner la remise en % :"))
print (f'{quantite} x {article}')
total = prix*quantite
remiseC = (total*remise)/100
payer = total-remiseC
print(f'total : {total:.2f} DH \nremise : {remiseC:.2f} DH \na payer : {payer:.2f} DH')