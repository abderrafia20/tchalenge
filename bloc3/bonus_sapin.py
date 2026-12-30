h = int(input("donner nobre des line :"))
esp = h-1
nEt = 1
for i in range(h):
    print(" "*esp , "*"*nEt)
    esp=esp-1
    nEt=nEt+2