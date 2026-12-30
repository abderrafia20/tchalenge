volum = float(input("donner Volume en m³ : "))

if volum > 14 :
    res = (6*2)+(14*5)+((volum-20)*8)

    # print(f'À payer : {res} DH')

elif volum <=0 :
    print("erreur Volume est < a 0")
elif volum <= 14 :
    res = 6*2+(volum-6)*5
elif volum <= 6 :
    res = volum*2

print(f'À payer : {res} DH')
