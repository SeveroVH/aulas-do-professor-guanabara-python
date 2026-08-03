nota = int(input("insira sua nota: "))
if nota <0:
    print("Nota negativa?")
elif nota >=9:
    print("exelente")
elif nota >=7:
    print("bom")
elif nota >=5:
    print("Nota regular")
elif nota <5:
    print("Nota Insuficiente")
else:
    print("nota inválida")
   