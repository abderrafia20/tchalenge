def mention(note, bareme):

    if note < 0 or note > bareme:
        return "Note Invalide"

    elif note >= bareme * 0.8:
        return "Très bien"

    elif note >= bareme * 0.7:
        return "Bien"

    elif note >= bareme * 0.6:
        return "Assez bien"

    elif note >= bareme * 0.5:
        return "Passable"

    else:
        return "Non admis"


note = float(input("Note : "))
bareme = float(input("Barème : "))

print(mention(note, bareme))
