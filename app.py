import random

num_secreto = random.randint(1,6)
print(num_secreto)
tentativas = 0
palpite = int(input("Digite seu numero de 1 a 6"))


while True:
    try:
        palpite = int(input("Digite outro numero "))
        tentativas +=1
                      
        if num_secreto == palpite:
            print("O numero secreto é {num_secreto}")
            print("Você acertou o numero secreto em {tentativas} tentativas! ")
            break
        else:
            print("Errou tente novamente")
                          
    except ValueError:
                      
        print("Digite um numero valido")       
                          