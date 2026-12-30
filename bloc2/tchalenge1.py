age = 18 
if age >= 18 :
    print("majeur")
else :
    print("mineure")


print(5 == 5, 5 != 3)
print(18 >= 18, 18 > 18)


note = 13
if note >= 14:
    print("bien")
elif note >= 10:
    print("passable")
else:
    print("non admis")

print(note>=0 and note<=20)
print(note<0 and note>20)

print(17 >= 18)
print(18 >= 18)
print(19 >= 18)

nbr = int(input("donner un nombre"))
if nbr%2 == 0 :
    print("un nobre cest un pair")
else :
    print("inpair")


nombre = int(input('nombre :'))
if nombre == 0:
    print('zero')
elif nombre % 2 == 0:
    print('pair')
else:
    print('impair')

note = 16

if note >= 10:
    print('passable')

if note >= 14:
    print('bien')
    


note = int(input('note :'))

if 0 <= note <=20 :
    print('entre 0 et 20')
elif note < 0 or note > 20:
    print('invalid')