palavra = ("meu nome")

letras =list("meunome")
posicao = 0

for letra in letras:
    if letra != "n":
        posicao = posicao + 1 
    else:
        print(posicao)