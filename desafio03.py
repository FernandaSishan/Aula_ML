velocidade = float(input("Velocidade: "))
excesso = velocidade - 60
multa = excesso * 10
limite = 60

if velocidade > 60:
    print("Multa = R$", multa)
    print("Velocidade = ", velocidade)
    print("Excesso: ", excesso)
    print("Limite: ", limite)
else:
    print("Não tem multa")