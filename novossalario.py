salario = float(input("Salário: "))

novosalario10 = salario + (1250*10/100)
novosalario15 = salario + (1250*15/100)

if salario > 1250:
    print("Seu novo salário é: ", novosalario10)
elif salario <= 1250:
    print("Seu novo salário é: ",novosalario15)