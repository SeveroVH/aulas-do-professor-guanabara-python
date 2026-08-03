valor = int(input("insira o valor da sua compra: "))
if valor <=0:
  print("Valor inválido")
elif valor <=100:
 print(valor)
 print('você recebeu 0% de desconto')
elif valor <=500:
    print(valor*0.90)
    print("você recebeu 10% de desconto!")
else:
 print(valor*0.80)
 print('você recebeu 20% de desconto!')

