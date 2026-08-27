nota = float(input("Informe a nota: "))

if (nota >= 7) and (nota <= 10):
    print("Aluno Aprovado!!!") 

elif (nota >= 5) and (nota <= 6.9):
    print("Aluno em Recuperação")

elif (nota > 0) and (nota <= 4.9):
    print("Aluno Reprovado")

else:
    print("Nota Invalida")
