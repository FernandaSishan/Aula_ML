print("*"*30)
nome = input("Digite o nome: ")
idade = int(input("Digite a idade: "))
valorCompra = float(input("Informe o valor da compra: "))
print("*"*30)

#Regra 1 - Classificação por idade

if (idade >=0 and idade <= 12):
    categoria = "Criança"
elif (idade >= 13 and idade <= 17):
    categoria = "Adolescente"
elif (idade >= 18 and idade <= 59):
    categoria = "Adulto"
else:
    categoria = "Idoso"

#Regra 2 - Desconto

if valorCompra > 500:
    desconto = valorCompra*0.10
    percentual = 10
elif valorCompra > 200:
    desconto = valorCompra*0.05
    percentual = 5
else:
    print("Você não tem desconto")
    percentual = 0

novovalor = valorCompra - desconto

#Regra 3 - Mostrar o resultado

print(f"O nome é: {nome}")
print(f"A idade é: {idade}")
print(f"Sua categoria é: {categoria}")
print(f"O valor da sua compra é: R$ {valorCompra:.2f}")
print(f"O percentual de desconto é: {percentual}%")
print(f"O valor do desconto é: R$ {desconto:.2f}")
print(f"O valor final da sua compra é: {novovalor}")



