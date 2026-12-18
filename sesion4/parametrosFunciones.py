def evaluar(notas, meta=16):
    media = sum(notas) / len(notas)
    return media, media >= meta


nota, cumple = evaluar([12, 15, 18])
print (nota , cumple)
