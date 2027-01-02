def factorielle(n) :
    s = 1
    

    for i in range(1, n+1):
        s=s*i
    return s
    

def est_carre_parfait(nombre) :
    
    
    i = 0

    while i * i <= nombre:
        if i * i == nombre:
            return True
        i += 1

    return False

print(factorielle(5))
print(factorielle(0))
print(est_carre_parfait(49))
print(est_carre_parfait(50))
