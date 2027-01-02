
def est_premier(n):

    cmp = 0
    i=1
    while i<=n:
        
        
        if n%i == 0:
            cmp+=1
        i+=1
    if cmp == 2 :
        return True
    else:
        return False









    for i in range(2,10):
        if n == i :
                return True
        if n%i == 0 :
            return False
    return True

        
        
print(est_premier(2))
print(est_premier(91))
print(est_premier(999999))