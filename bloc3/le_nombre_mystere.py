import random
n = int(input('Ton nombre de 1 a 100:'))
res = int(random.randint(1, 100))
cmp=1
while n != res:
    if n>res :
        print("Trop grand")
    else:
        print("Trop petit")
    n = int(input('Ton nombre de 1 a 100:'))
    cmp = cmp+1

print(f'Bravo, trouvé en {cmp} essais')