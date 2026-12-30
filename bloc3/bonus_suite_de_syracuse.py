nbr = int(input("donner un nombre :"))
cmp = 0
max = 0
while nbr!=1 :
    if nbr%2==0:
        nbr=nbr//2
    else:
        nbr=nbr*3+1
        if nbr > max:
            max = nbr
    cmp =cmp+ 1

print(f'{cmp} étapes, maximum {max}')