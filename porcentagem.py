salario = float(input("Digite o salário: "))
aumento1 = salario + (salario*0.10)
aumento2 = salario + (salario*0.15)

if salario > 1250:
    print("Seu novo salário é: ", aumento1)
elif salario <= 1250:
    print("Seu novo salário é: ",aumento2)