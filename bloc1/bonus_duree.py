dureS = int(input("Durée en secondes :"))
h = dureS // 3600
dureS = dureS % 3600
min = dureS // 60
if( min < 10):
    min = "0"+str(min)
sec = dureS % 60
if( sec < 10):
    sec = "0"+str(sec)

print (f'{h} h {min} min {sec} s')
