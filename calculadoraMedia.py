#Uma empresa deseja calcular a média dos valores informados por seus funcionários. 

#Desenvolva um programa que leia números até uma condição de parada e exiba a média. 

soma = 0
contador = 0

while True:
    numero = int(input("Digite um número: "))
    soma += numero
    contador += 1

    resposta = int(input("1 - Continuar\n2 - Parar\n"))

    if resposta == 2:
        break

media = soma / contador

print("A média é:", media) 