região = str(input("vamos determinar o valor do seu frete. Qual sua região?: ")).lower()
if região == "sul":
   print("frete de 10 reais")
elif região == "sudeste":
   print("Seu frete ficou 15 reais")
elif região == "norte":
   print("Seu frete ficou 30 Reais")
else:
   print("não atendemos nesse local!")